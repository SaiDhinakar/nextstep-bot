# Let's expand the training data significantly and create more comprehensive datasets

# Create expanded training data with many more Q&A pairs
expanded_training_data = []

# After 10th detailed questions
after_10th_questions = [
    {
        "intent": "after_10th_streams",
        "question": "What streams can I choose after 10th?",
        "answer": "After 10th, you can choose from: 1) Science Stream - PCM (Physics, Chemistry, Maths) for engineering, PCB (Physics, Chemistry, Biology) for medical, PCMB for both options. 2) Commerce Stream - for CA, CS, MBA, banking, finance careers. 3) Arts/Humanities - for civil services, law, journalism, teaching. 4) Vocational courses - Polytechnic, ITI, paramedical for immediate job opportunities."
    },
    {
        "intent": "science_pcm_careers",
        "question": "What careers can I pursue with PCM?",
        "answer": "PCM (Physics, Chemistry, Mathematics) career options: 1) Engineering - B.Tech/B.E. in Computer Science, Mechanical, Civil, Electrical, Electronics branches, 2) Architecture - B.Arch for building design, 3) Defense - Navy, Air Force technical branches, 4) B.Sc. in Physics, Chemistry, Mathematics, Statistics, 5) Aviation - Pilot training, Aircraft Maintenance Engineering, 6) Merchant Navy, 7) Research in pure sciences."
    },
    {
        "intent": "science_pcb_careers", 
        "question": "What careers can I pursue with PCB?",
        "answer": "PCB (Physics, Chemistry, Biology) career options: 1) Medical - MBBS (Doctor), BDS (Dentist), BAMS (Ayurveda), BHMS (Homeopathy), 2) Pharmacy - B.Pharmacy, D.Pharmacy, 3) Nursing - B.Sc. Nursing, ANM, GNM, 4) Allied Health - Physiotherapy, Occupational Therapy, Medical Lab Technology, 5) Biotechnology, Microbiology, Biochemistry, 6) Veterinary Science, 7) Agriculture, Forestry, 8) Life Sciences research."
    },
    {
        "intent": "commerce_stream_benefits",
        "question": "Why should I choose Commerce stream?",
        "answer": "Commerce stream benefits: 1) Excellent job opportunities in banking, finance, insurance sectors, 2) Professional courses - CA (Chartered Accountant), CS (Company Secretary), CMA with high salaries, 3) Management studies - MBA, BBA for leadership roles, 4) Government jobs - Banking exams, SSC, customs, taxation departments, 5) Entrepreneurship opportunities, 6) Lower education costs compared to engineering/medical, 7) Good work-life balance in many careers."
    },
    {
        "intent": "arts_stream_scope",
        "question": "What is the scope of Arts stream?",
        "answer": "Arts stream scope: 1) Civil Services - IAS, IPS, IFS with prestige and power, 2) Law - LLB leading to lawyer, judge, legal advisor careers, 3) Journalism - Print, electronic, digital media careers, 4) Teaching - School, college professor with good job security, 5) Social Work - NGO, community development, 6) Psychology - Counseling, clinical practice, 7) Languages - Translation, interpretation, 8) Creative fields - Writing, content creation, 9) Research - Historical, sociological studies."
    }
]

# 11th-12th subject combinations
subject_combination_questions = [
    {
        "intent": "class_11_subject_combinations",
        "question": "What subject combinations are available in 11th?",
        "answer": "Class 11 subject combinations: Science - 1) PCM + English + Optional (Computer Science/Physical Education), 2) PCB + English + Optional (Computer Science/Psychology), 3) PCMB + English (all four sciences). Commerce - Accountancy + Business Studies + Economics + English + Optional (Maths/Computer Science). Arts - History + Geography + Political Science + English + Optional (Economics/Sociology/Psychology/Philosophy)."
    },
    {
        "intent": "optional_subjects_11th",
        "question": "What optional subjects can I choose in 11th?",
        "answer": "Optional subjects in 11th: Science stream - Computer Science, Physical Education, Psychology, Economics, Home Science. Commerce stream - Mathematics, Computer Science, Physical Education, Informatics Practices, Entrepreneurship. Arts stream - Economics, Sociology, Psychology, Philosophy, Home Science, Fine Arts, Music, Dance, Foreign languages (French, German, Spanish), Sanskrit, Regional languages."
    },
    {
        "intent": "pcmb_advantages",
        "question": "What are the advantages of taking PCMB?",
        "answer": "PCMB (Physics, Chemistry, Mathematics, Biology) advantages: 1) Keeps both engineering and medical options open, 2) Can appear for JEE Main/Advanced and NEET both, 3) Access to interdisciplinary fields like Biomedical Engineering, Biotechnology, Bioinformatics, 4) Agricultural Engineering opportunities, 5) Environmental Science careers, 6) Food Technology, 7) More flexibility in career decisions at class 12 level, 8) Strong foundation in all basic sciences."
    }
]

# Engineering detailed questions
engineering_questions = [
    {
        "intent": "computer_science_engineering",
        "question": "What is Computer Science Engineering?",
        "answer": "Computer Science Engineering (CSE): 4-year B.Tech program focusing on software development, algorithms, data structures, programming languages. Career opportunities: Software Developer (₹3-12 LPA), Data Scientist (₹6-18 LPA), AI/ML Engineer (₹8-25 LPA), Cybersecurity Analyst (₹5-15 LPA), Product Manager (₹10-30 LPA). Top companies: Google, Microsoft, Amazon, TCS, Infosys. Required skills: Programming (Java, Python, C++), problem-solving, logical thinking, mathematics."
    },
    {
        "intent": "mechanical_engineering_scope",
        "question": "What is the scope of Mechanical Engineering?",
        "answer": "Mechanical Engineering scope: Design, manufacture, and maintenance of mechanical systems. Career paths: Design Engineer (₹3-8 LPA), Production Engineer (₹3-7 LPA), Automotive Engineer (₹4-10 LPA), HVAC Engineer (₹3-6 LPA), Research & Development (₹5-12 LPA). Industries: Automotive (Tata Motors, Mahindra), Manufacturing (L&T, BHEL), Aerospace (HAL, ISRO), Power generation. Skills needed: CAD software, thermodynamics, mechanics, problem-solving."
    },
    {
        "intent": "civil_engineering_careers",
        "question": "What careers are available in Civil Engineering?",
        "answer": "Civil Engineering careers: Structural Engineer (₹3-8 LPA) - building design, Construction Manager (₹4-10 LPA) - project management, Urban Planner (₹4-8 LPA) - city development, Transportation Engineer (₹3-7 LPA) - roads, railways, Water Resources Engineer (₹3-6 LPA) - dams, irrigation, Government jobs - PWD, railways, CPWD. Top companies: L&T, DLF, Godrej Properties, Sobha Developers. Skills: AutoCAD, project management, surveying, materials knowledge."
    },
    {
        "intent": "electrical_engineering_opportunities", 
        "question": "What opportunities are there in Electrical Engineering?",
        "answer": "Electrical Engineering opportunities: Power Systems Engineer (₹3-8 LPA) - electricity generation/distribution, Electronics Engineer (₹3-7 LPA) - circuit design, Control Systems Engineer (₹4-9 LPA) - automation, Renewable Energy Engineer (₹4-8 LPA) - solar, wind power. Companies: Siemens, ABB, Schneider Electric, BHEL, NTPC. Government: State Electricity Boards, Power Grid Corporation. Skills: Circuit analysis, power systems, programming, electronics knowledge."
    }
]

# Medical field questions
medical_questions = [
    {
        "intent": "mbbs_career_path",
        "question": "What is the career path after MBBS?",
        "answer": "MBBS career path: 1) General Practice - Clinic/Hospital (₹4-10 LPA), 2) Specialization - MD/MS through NEET-PG (₹8-50 LPA depending on specialty), 3) Government Medical Officer (₹6-12 LPA), 4) Private Hospital employment (₹5-15 LPA), 5) Medical Research, 6) Teaching - Medical college professor, 7) Administrative roles in healthcare. Popular specializations: Cardiology, Neurology, Orthopedics, Pediatrics, Dermatology, Radiology."
    },
    {
        "intent": "dental_career_options",
        "question": "What are the career options in dentistry?",
        "answer": "Dental career options after BDS: 1) Private Practice - Own dental clinic (₹5-20 LPA), 2) Hospital Dentist (₹3-8 LPA), 3) Specialization - MDS in Orthodontics, Oral Surgery, Periodontics (₹8-25 LPA), 4) Dental Products Companies, 5) Teaching in dental colleges, 6) Government dental services, 7) Dental Tourism sector. Skills needed: Manual dexterity, patience, attention to detail, communication skills. Investment: Clinic setup costs ₹5-15 lakhs."
    },
    {
        "intent": "pharmacy_career_scope",
        "question": "What is the career scope in Pharmacy?",
        "answer": "Pharmacy career scope: 1) Hospital Pharmacist (₹3-6 LPA), 2) Community Pharmacy (₹2-5 LPA), 3) Pharmaceutical Industry - Drug development, quality control (₹3-8 LPA), 4) Medical Representative (₹3-7 LPA), 5) Drug Inspector (₹4-8 LPA government job), 6) Clinical Research (₹4-10 LPA), 7) Regulatory Affairs, 8) Own pharmacy business. Higher studies: M.Pharmacy, PhD for research careers. Companies: Sun Pharma, Dr. Reddy's, Cipla, Lupin."
    },
    {
        "intent": "nursing_career_growth",
        "question": "What is the career growth in nursing?",
        "answer": "Nursing career growth: Entry level - Staff Nurse (₹2-4 LPA), Experienced - Senior Nurse (₹4-8 LPA), Administrative - Nursing Supervisor (₹6-12 LPA), Specialized - ICU, OT, Emergency (₹5-10 LPA). International opportunities: USA, UK, Canada, Australia (₹15-30 LPA). Higher education: M.Sc. Nursing, Nursing Administration. Specializations: Critical Care, Pediatric, Psychiatric, Community Health nursing. Job security: Very high, essential healthcare service."
    }
]

# Commerce and management questions
commerce_questions = [
    {
        "intent": "ca_career_details",
        "question": "Tell me about CA (Chartered Accountancy) career",
        "answer": "CA (Chartered Accountant) career: India's premier financial qualification. Course duration: 3-4 years with Foundation, Intermediate, Final levels plus articleship. Career options: Public Practice (₹8-50 LPA), Corporate jobs - CFO, Finance Manager (₹10-30 LPA), Government - Income Tax, CAG (₹8-15 LPA), Consulting firms (₹12-40 LPA). Skills: Accounting, taxation, auditing, financial analysis. Success rate: 5-10% making it highly prestigious and well-paid."
    },
    {
        "intent": "cs_company_secretary",
        "question": "What is CS (Company Secretary) course?",
        "answer": "CS (Company Secretary) course: Professional course for corporate governance and compliance. Duration: 3 levels - Foundation, Executive, Professional. Career roles: Company Secretary (₹6-15 LPA), Compliance Officer (₹5-12 LPA), Corporate Legal roles (₹8-20 LPA), Independent practice (₹5-25 LPA). Top recruiters: Listed companies, MNCs, banks, government PSUs. Skills: Law knowledge, corporate governance, secretarial practice, communication. Advantage: Lower competition than CA."
    },
    {
        "intent": "bcom_career_options",
        "question": "What can I do after B.Com?",
        "answer": "B.Com career options: 1) Higher studies - MBA, M.Com, CA, CS, 2) Banking - Bank PO, Clerk through IBPS (₹3-8 LPA), 3) Government - SSC CGL, Income Tax Inspector (₹4-8 LPA), 4) Private - Accountant, Finance Executive (₹2-5 LPA), 5) Insurance sector (₹3-6 LPA), 6) Teaching after M.Com, 7) Own business/trading. Specializations: Accounting, Finance, Banking, International Business, E-commerce."
    },
    {
        "intent": "mba_specializations",
        "question": "What are the MBA specializations?",
        "answer": "MBA specializations: 1) Finance - Investment banking, corporate finance (₹8-25 LPA), 2) Marketing - Brand management, digital marketing (₹6-20 LPA), 3) HR - Talent management, organizational development (₹6-15 LPA), 4) Operations - Supply chain, project management (₹7-18 LPA), 5) Strategy - Business consulting (₹10-30 LPA), 6) International Business - Global markets, 7) Healthcare Management, 8) Rural Management, 9) Digital Marketing, 10) Business Analytics."
    }
]

# Combine all questions
all_training_data = (expanded_training_data + after_10th_questions + 
                    subject_combination_questions + engineering_questions + 
                    medical_questions + commerce_questions)

print(f"Created comprehensive training dataset with {len(all_training_data)} Q&A pairs")

# Save the expanded dataset
with open('comprehensive_indian_education_chatbot.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=['intent', 'question', 'answer'])
    writer.writeheader()
    writer.writerows(all_training_data)

print("Saved as: comprehensive_indian_education_chatbot.csv")