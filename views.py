import os
import tempfile
import json
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.conf import settings
from .models import Skill, StudentProfile
from .ml.matcher import get_recommendations,get_skill_gap, load_jobs_data
from .ml.resume_analyzer import extract_text_from_pdf, extract_skills_from_text
from .ml.ai_assistant import get_chat_response


# ============================================================
# 1. HOME VIEW (Naya Landing Page)
# ============================================================
def home_view(request):
    # Agar user pehle se login hai, toh seedha dashboard bhejo
    if request.user.is_authenticated:
        return redirect('dashboard')
    # Warna naya home page render karo
    return render(request, 'recommendation/home.html')


# ============================================================
# 2. DASHBOARD
# ============================================================
@login_required
def dashboard_view(request):
    user = request.user
    
    # User ki skills database se nikaalo
    skills = Skill.objects.filter(user=user)
    skills_list = [skill.name for skill in skills]
    
    # Agar skills hain, toh recommendations nikaalo
    recommendations = []
    if skills_list:
        recommendations = get_recommendations(skills_list, top_n=5)
    
    context = {
        'user': user,
        'skills': skills,
        'recommendations': recommendations,
    }
    return render(request, 'dashboard.html', context)


# ============================================================
# 3. RESUME UPLOAD
# ============================================================
@login_required
def upload_resume_view(request):
    if request.method == 'POST' and request.FILES.get('resume'):
        resume_file = request.FILES['resume']
        
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as temp_file:
            for chunk in resume_file.chunks():
                temp_file.write(chunk)
            temp_path = temp_file.name
        
        try:
            print("PDF Read ho rahi hai...") 
            text = extract_text_from_pdf(temp_path)
            
            if text:
                print("Text mil gaya. Skills extract ho rahi hain...") 
                extracted_skills = extract_skills_from_text(text)
                print(f"Extracted Skills: {extracted_skills}") 
                
                user = request.user
                Skill.objects.filter(user=user).delete()
                
                for skill_name in extracted_skills:
                    Skill.objects.create(
                        user=user,
                        name=skill_name,
                        proficiency_level='intermediate'
                    )
                
                StudentProfile.objects.get_or_create(user=user)
                print("Skills database mein save ho gayi!") 
            else:
                print("Error: PDF se koi text nahi mila.") 
                
            return redirect('dashboard')
            
        except Exception as e:
            print(f"----------------- ERROR AAYA: {e} -----------------") 
            return redirect('dashboard')
        finally:
            if os.path.exists(temp_path):
                os.unlink(temp_path)
    
    return redirect('dashboard')


# ============================================================
# 4. AI CHATBOT
# ============================================================
@login_required
def chatbot_view(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        user_message = data.get('message', '')
        
        user = request.user
        skills = Skill.objects.filter(user=user)
        skills_list = [skill.name for skill in skills]
        
        ai_response = get_chat_response(user_message, skills_list, user.full_name)
        
        return JsonResponse({'response': ai_response})
    
    return JsonResponse({'error': 'Only POST requests are allowed'}, status=405)


# ============================================================
# 5. ADD SINGLE SKILL
# ============================================================
@login_required
def add_skill_view(request):
    if request.method == 'POST':
        skill_name = request.POST.get('skill_name', '').strip().lower()
        if skill_name:
            # Skill ko database mein save karo
            Skill.objects.get_or_create(
                user=request.user, 
                name=skill_name,
                defaults={'proficiency_level': 'intermediate'}
            )
    return redirect('dashboard')


# ============================================================
# 6. MANUAL MATCH (Multiple Skills)
# ============================================================
@login_required
def manual_match_view(request):
    if request.method == 'POST':
        # User ne jo skills comma lagakar type ki hain, unhe alag karo
        skills_input = request.POST.get('skills_input', '')
        skills_list = [s.strip().lower() for s in skills_input.split(',') if s.strip()]
        
        # Database mein save karo
        Skill.objects.filter(user=request.user).delete() # Purani clear karo
        for skill_name in skills_list:
            Skill.objects.create(user=request.user, name=skill_name, proficiency_level='intermediate')
        
        return redirect('dashboard')
        
    return render(request, 'recommendation/manual_match.html')




@login_required
def skill_gap_view(request):
    user = request.user
    skills = Skill.objects.filter(user=user)
    skills_list = [skill.name for skill in skills]
    
    gap_data = None
    if skills_list:
        recommendations = get_recommendations(skills_list, top_n=1)
        if recommendations:
            best_job_id = recommendations[0]['job_id']
            gap_data = get_skill_gap(skills_list, best_job_id)
            
    context = {
        'skills': skills_list,
        'gap_data': gap_data,
    }
    return render(request, 'recommendation/skill_gap.html', context)


@login_required
def learning_roadmap_view(request):
    user = request.user
    skills = Skill.objects.filter(user=user)
    skills_list = [skill.name for skill in skills]
    
    roadmap_data = []
    if skills_list:
        recommendations = get_recommendations(skills_list, top_n=5)
        all_missing = set()
        for job in recommendations:
            for skill in job['missing_skills']:
                all_missing.add(skill)
        
        df = load_jobs_data()
        for skill in all_missing:
            count = df['skills_list'].apply(lambda x: skill in x).sum()
            if count > 0:
                roadmap_data.append({'skill': skill, 'demand': count})
        
        roadmap_data = sorted(roadmap_data, key=lambda x: x['demand'], reverse=True)

    context = {
        'roadmap': roadmap_data[:8], # Top 8 skills
    }
    return render(request, 'recommendation/learning_roadmap.html', context)






