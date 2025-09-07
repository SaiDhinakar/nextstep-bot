# Let's create even more comprehensive data including Tamil Nadu specific and additional domains

# Add Tamil Nadu specific detailed questions
tn_specific_questions = [
    {
        "intent": "tn_samacheer_kalvi",
        "question": "What is Samacheer Kalvi in Tamil Nadu?",
        "answer": "Samacheer Kalvi is Tamil Nadu's Uniform System of School Education implemented to provide quality education without discrimination. Features: 1) Same syllabus for all schools (government, matriculation, CBSE), 2) Uniform textbooks and curriculum, 3) Equal opportunities for all students regardless of economic background, 4) Integration of 45,000 state board schools, 11,000 matriculation schools, 25 oriental schools, and 50 Anglo-Indian schools, 5) Books available in Tamil and English medium."
    },
    {
        "intent": "tn_hsc_vocational_groups",
        "question": "What vocational groups are available in Tamil Nadu HSC?",
        "answer": "Tamil Nadu HSC vocational groups (Group codes 701-800): 1) Agriculture & related fields, 2) Textile Technology, 3) Automobile Engineering, 4) Computer Hardware & Networking, 5) Nursing Course, 6) Hotel Management & Catering, 7) Fashion Designing, 8) Beauty & Wellness, 9) Food Processing Technology, 10) Electronics Engineering, 11) Mechanical Engineering trades, 12) Civil Engineering, 13) Fisheries, 14) Co-operative Management, 15) Photography, 16) Music combinations. These provide direct job opportunities after 12th."
    },
    {
        "intent": "tn_board_exam_system",
        "question": "How does Tamil Nadu board exam system work?",
        "answer": "Tamil Nadu board exam system: 1) SSLC (10th) and HSC (12th) conducted by Tamil Nadu State Board, 2) Exams in March-April annually, 3) Question papers in Tamil and English (some subjects in 6 languages), 4) Passing criteria: 35 marks out of 100 in each subject, 5) Subjects with practicals: Theory 70 marks, Practical 20 marks, Internal 10 marks, 6) Language options: Tamil, Hindi, Kannada, Telugu, Malayalam, Urdu, Sanskrit, Arabic, French, German, 7) Results typically declared in May."
    },
    {
        "intent": "tn_engineering_admission",
        "question": "How does engineering admission work in Tamil Nadu?",
        "answer": "Tamil Nadu engineering admission through TNEA (Tamil Nadu Engineering Admissions): 1) Based on 12th marks (no separate entrance exam), 2) Cutoff marks calculated for each branch and college, 3) Counseling conducted by Anna University, 4) Seats available in government, aided, and self-financing colleges, 5) Reservation: 69% for various categories, 6) Special categories: Sports, Ex-servicemen, Differently-abled, 7) Online application and document verification process, 8) Multiple rounds of counseling for seat allotment."
    }
]

# Add government job detailed questions
government_job_questions = [
    {
        "intent": "upsc_exam_details",
        "question": "Tell me about UPSC civil services exam",
        "answer": "UPSC Civil Services Examination: India's most prestigious exam for IAS, IPS, IFS officers. Process: 1) Preliminary exam (Objective) - General Studies + CSAT, 2) Main exam (Descriptive) - 9 papers including optional subject, 3) Personality test (Interview), 4) Total duration: 12-18 months. Eligibility: Graduation, age 21-32 years. Services: IAS (₹7-12 LPA), IPS (₹7-12 LPA), IFS (₹7-12 LPA), Group A services. Attempts: General - 6, OBC - 9, SC/ST - unlimited till age limit."
    },
    {
        "intent": "ssc_cgl_exam",
        "question": "What is SSC CGL exam?",
        "answer": "SSC CGL (Staff Selection Commission Combined Graduate Level): Central government recruitment exam. Stages: 1) Tier-I (Computer Based) - General Intelligence, Quantitative Aptitude, English, General Awareness, 2) Tier-II (Computer Based) - Quantitative Abilities, English Language, Statistics (for specific posts), 3) Tier-III (Descriptive) - Essay/Letter writing, 4) Tier-IV (Skill test) - Data Entry/Computer Proficiency. Posts: Assistant, Inspector, Sub-Inspector, Examiner, Analyst. Salary: ₹4-7 LPA with government benefits."
    },
    {
        "intent": "banking_exams_india",
        "question": "What are the banking exams in India?",
        "answer": "Banking exams in India: 1) IBPS PO (Probationary Officer) - ₹4-8 LPA, management trainee positions, 2) IBPS Clerk - ₹2.5-4 LPA, clerical positions, 3) SBI PO/Clerk - India's largest bank recruitment, 4) RBI Grade B - ₹8-15 LPA, central bank positions, 5) NABARD - rural development banking, 6) Regional Rural Banks (RRB), 7) IBPS SO (Specialist Officer) - IT, Law, Agriculture, Marketing. Exam pattern: Prelims + Mains + Interview. Eligibility: Graduation for PO, 12th pass for Clerk."
    },
    {
        "intent": "teaching_government_jobs",
        "question": "What are the government teaching jobs?",
        "answer": "Government teaching jobs: 1) Primary Teacher (TET qualified) - ₹2.5-4 LPA, 2) Secondary Teacher (TGT) - B.Ed required, ₹3-5 LPA, 3) Senior Secondary Teacher (PGT) - Post-graduation + B.Ed, ₹4-6 LPA, 4) College Lecturer - NET/SET qualified, ₹4-8 LPA, 5) University Professor - PhD required, ₹6-15 LPA. Recruitment: State Education Departments, UGC, CSIR. Benefits: Job security, pension, medical facilities, holidays. Exams: State TET, CTET, NET, SET, SLET."
    }
]

# Add emerging career fields
emerging_career_questions = [
    {
        "intent": "data_science_career",
        "question": "What is Data Science as a career?",
        "answer": "Data Science career: High-demand field analyzing big data for business insights. Skills required: Statistics, Python/R programming, Machine Learning, SQL, Data Visualization. Career path: Data Analyst (₹3-6 LPA) → Data Scientist (₹6-15 LPA) → Senior Data Scientist (₹12-25 LPA) → Chief Data Officer (₹25+ LPA). Industries: IT, Banking, E-commerce, Healthcare, Manufacturing. Companies: Google, Amazon, Flipkart, Ola, Swiggy. Education: B.Tech CSE/IT, B.Sc. Statistics/Mathematics + Data Science certification."
    },
    {
        "intent": "artificial_intelligence_careers",
        "question": "What are the career opportunities in AI?",
        "answer": "AI career opportunities: 1) AI Engineer (₹6-20 LPA) - develop AI systems, 2) Machine Learning Engineer (₹8-25 LPA) - build ML models, 3) AI Research Scientist (₹10-30 LPA) - research new AI methods, 4) AI Product Manager (₹12-35 LPA) - manage AI products, 5) Computer Vision Engineer (₹8-22 LPA) - image/video analysis, 6) NLP Engineer (₹7-20 LPA) - language processing. Required: B.Tech CSE/IT + AI specialization, M.Tech AI/ML, online certifications. Top companies: Google, Microsoft, NVIDIA, OpenAI, Indian startups."
    },
    {
        "intent": "cybersecurity_career_path",
        "question": "What is the career path in Cybersecurity?",
        "answer": "Cybersecurity career path: Entry - Security Analyst (₹3-6 LPA), Mid-level - Security Engineer (₹6-12 LPA), Senior - Security Architect (₹12-25 LPA), Leadership - CISO (₹25+ LPA). Specializations: 1) Ethical Hacking, 2) Network Security, 3) Application Security, 4) Cloud Security, 5) Digital Forensics. Certifications: CEH, CISSP, CISM, CompTIA Security+. Education: B.Tech CSE + Cybersecurity specialization. High demand due to increasing cyber threats. Government opportunities in defence, intelligence agencies."
    },
    {
        "intent": "digital_marketing_scope",
        "question": "What is the scope of Digital Marketing?",
        "answer": "Digital Marketing scope: 1) SEO Specialist (₹2-6 LPA), 2) Social Media Manager (₹3-8 LPA), 3) Content Marketing Manager (₹4-10 LPA), 4) PPC Specialist (₹3-7 LPA), 5) Digital Marketing Manager (₹6-15 LPA), 6) Growth Hacker (₹5-12 LPA). Skills: Google Ads, Facebook Ads, Analytics, Content creation, SEO/SEM. Industries: E-commerce, Startups, Agencies, Traditional companies going digital. Freelancing opportunities abundant. Education: Any graduation + Digital Marketing certification. High growth field with remote work options."
    }
]

# Add more technical and professional courses
technical_professional_questions = [
    {
        "intent": "polytechnic_diploma_details",
        "question": "What are polytechnic diploma courses?",
        "answer": "Polytechnic diploma courses (3 years after 10th): Branches - 1) Computer Engineering - Software development, hardware, 2) Mechanical Engineering - Manufacturing, automobile, 3) Civil Engineering - Construction, surveying, 4) Electrical Engineering - Power systems, electronics, 5) Electronics & Communication - Telecom, embedded systems. Career: Junior Engineer (₹2-5 LPA), Technician roles, Government technical jobs. Advantages: Practical training, industry exposure, lateral entry to B.Tech 2nd year, lower fees (₹50K-1L total), quick employment. Top institutes: Government polytechnics in each state."
    },
    {
        "intent": "iti_courses_scope",
        "question": "What is the scope of ITI courses?",
        "answer": "ITI (Industrial Training Institute) courses scope: Duration: 1-2 years after 10th. Popular trades: 1) Electrician - ₹15-25K monthly, 2) Fitter - Mechanical assembly, maintenance, 3) Welder - Construction, manufacturing industries, 4) Computer Operator - Data entry, basic IT, 5) Automobile Mechanic - Vehicle repair, service stations. Career: Skilled technician, Supervisor, Government technical jobs (Railways, PSUs), Self-employment opportunities. Benefits: Immediate employment, hands-on training, government recognition, apprenticeship opportunities. Low fees: ₹1K-5K total."
    },
    {
        "intent": "paramedical_courses_options",
        "question": "What are the paramedical course options?",
        "answer": "Paramedical course options: 1) Medical Lab Technology (MLT) - 2-3 years, ₹2-5 LPA, 2) Radiology & Imaging Technology - 2-3 years, ₹3-6 LPA, 3) Operation Theatre Technology - 2 years, ₹3-5 LPA, 4) Physiotherapy - 4.5 years, ₹3-8 LPA, 5) Optometry - 4 years, ₹2-6 LPA, 6) Dental Hygienist - 2 years, ₹2-4 LPA, 7) Emergency Medical Technology - 2 years. Career: Hospitals, diagnostic centers, clinics, government health services. High demand due to expanding healthcare sector. Job security excellent."
    }
]

# Combine all new questions with previous ones
all_comprehensive_data = (all_training_data + tn_specific_questions + 
                         government_job_questions + emerging_career_questions + 
                         technical_professional_questions)

print(f"Created ultimate comprehensive dataset with {len(all_comprehensive_data)} Q&A pairs")

# Save the ultimate comprehensive dataset
with open('ultimate_indian_education_chatbot.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=['intent', 'question', 'answer'])
    writer.writeheader()
    writer.writerows(all_comprehensive_data)

# Also create a structured knowledge base for easy reference
knowledge_base = {
    "education_streams": {
        "after_10th": ["Science (PCM/PCB/PCMB)", "Commerce", "Arts/Humanities", "Vocational (Polytechnic, ITI, Paramedical)"],
        "science_careers": ["Engineering", "Medical", "Research", "Defense", "Aviation"],
        "commerce_careers": ["CA", "CS", "MBA", "Banking", "Finance", "Government"],
        "arts_careers": ["Civil Services", "Law", "Journalism", "Teaching", "Social Work"]
    },
    "popular_courses": {
        "engineering": ["Computer Science", "Mechanical", "Civil", "Electrical", "Electronics"],
        "medical": ["MBBS", "BDS", "Pharmacy", "Nursing", "Physiotherapy"],
        "management": ["MBA", "BBA", "Hotel Management"],
        "professional": ["CA", "CS", "Law", "Teaching"]
    },
    "entrance_exams": {
        "engineering": ["JEE Main", "JEE Advanced", "State CETs"],
        "medical": ["NEET-UG"],
        "management": ["CAT", "XAT", "MAT"],
        "law": ["CLAT", "AILET"],
        "design": ["NIFT", "NID"]
    },
    "salary_ranges": {
        "entry_level": {
            "engineering": "₹3-8 LPA",
            "medical": "₹4-8 LPA", 
            "ca": "₹6-12 LPA",
            "mba": "₹6-15 LPA",
            "government": "₹3-8 LPA"
        }
    }
}

# Save knowledge base as JSON
with open('education_knowledge_base.json', 'w', encoding='utf-8') as file:
    json.dump(knowledge_base, file, indent=2, ensure_ascii=False)

print("Files created:")
print("1. ultimate_indian_education_chatbot.csv")
print("2. education_knowledge_base.json")
print(f"Total Q&A pairs: {len(all_comprehensive_data)}")
print("Data is comprehensive and ready for Rasa chatbot training!")