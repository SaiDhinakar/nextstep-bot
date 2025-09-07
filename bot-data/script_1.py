# Now let's add Tamil Nadu specific education system data

tamil_nadu_education = {
    "tn_education_system": {
        "structure": "10+2+3 system (10 years school + 2 years higher secondary + 3 years graduation)",
        "board": "Tamil Nadu State Board of Secondary Education",
        "medium_of_instruction": ["Tamil", "English"],
        "assessment": {
            "class_10": "SSLC (Secondary School Leaving Certificate)",
            "class_12": "HSC (Higher Secondary Certificate)"
        }
    },
    
    "tn_higher_secondary_streams": {
        "academic_streams": [
            {
                "group_code": "101-110", 
                "name": "Science Groups",
                "combinations": [
                    "Physics + Chemistry + Mathematics + Statistics",
                    "Physics + Chemistry + Computer Science + Mathematics", 
                    "Physics + Chemistry + Biology + Mathematics",
                    "Physics + Chemistry + Biology + Computer Science"
                ]
            },
            {
                "group_code": "201-210",
                "name": "Commerce Groups", 
                "combinations": [
                    "Economics + Commerce + Accountancy + Computer Science",
                    "Economics + Commerce + Accountancy + Business Mathematics"
                ]
            },
            {
                "group_code": "301-310",
                "name": "Arts Groups",
                "combinations": [
                    "History + Economics + Political Science + Geography",
                    "History + Economics + Commerce + Accountancy",
                    "Economics + Political Science + Geography + Sociology"
                ]
            }
        ],
        "vocational_streams": [
            {
                "group_codes": "701-800",
                "specializations": [
                    "Agriculture", "Textile Technology", "Automobile Engineering",
                    "Computer Hardware & Networking", "Nursing", "Hotel Management",
                    "Fashion Designing", "Beauty & Wellness", "Food Processing",
                    "Electronics", "Mechanical Engineering", "Civil Engineering"
                ]
            }
        ]
    },
    
    "tn_unique_features": {
        "samacheer_kalvi": {
            "description": "Uniform system of school education implemented across Tamil Nadu",
            "objective": "To provide quality education without discrimination based on economic, social or cultural background",
            "implementation": "Integrated various school systems (State Board, Matriculation, Anglo-Indian, Oriental)"
        },
        "examination_system": {
            "languages_offered": ["Tamil", "Hindi", "Kannada", "Telugu", "Malayalam", "Urdu", "Sanskrit", "Arabic", "French", "German"],
            "question_paper_languages": ["Tamil", "English", "Telugu", "Kannada", "Malayalam", "Urdu"],
            "passing_criteria": "35 marks out of 100 in each subject"
        }
    }
}

# Add comprehensive entrance exams data
entrance_exams_data = {
    "engineering_exams": {
        "national": [
            {"name": "JEE Main", "for": "B.Tech/B.E. admission to NITs, IIITs, CFTIs", "frequency": "Twice a year"},
            {"name": "JEE Advanced", "for": "IIT admission", "frequency": "Once a year", "prerequisite": "JEE Main qualification"}
        ],
        "state_level": [
            {"name": "TNEA", "state": "Tamil Nadu", "for": "Engineering colleges in TN"},
            {"name": "COMEDK", "state": "Karnataka", "for": "Engineering colleges in Karnataka"},
            {"name": "TS EAMCET", "state": "Telangana", "for": "Engineering colleges in Telangana"}
        ]
    },
    "medical_exams": [
        {"name": "NEET-UG", "for": "MBBS, BDS, AYUSH courses", "frequency": "Once a year", "mandatory": "Yes for all medical courses"}
    ],
    "management_exams": [
        {"name": "CAT", "for": "IIMs and top B-schools", "frequency": "Once a year"},
        {"name": "XAT", "for": "XLRI and other management institutes"},
        {"name": "MAT", "for": "Various management colleges"}
    ],
    "other_exams": [
        {"name": "CLAT", "for": "National Law Universities", "course": "LLB"},
        {"name": "NIFT", "for": "Fashion Design courses"},
        {"name": "NID", "for": "Design courses"},
        {"name": "AIEED", "for": "Environmental and ecological sciences"}
    ]
}

# Comprehensive career interest mapping
career_interest_mapping = {
    "analytical_logical": {
        "description": "Students who enjoy problem-solving, mathematics, and logical thinking",
        "suitable_streams": ["Science (PCM)", "Computer Science", "Engineering"],
        "career_paths": ["Engineering", "Data Science", "Research", "Architecture", "Analytics"]
    },
    "biological_medical": {
        "description": "Students interested in biology, human body, and healthcare",
        "suitable_streams": ["Science (PCB)", "Medical"],
        "career_paths": ["Doctor", "Nurse", "Pharmacist", "Biotechnology", "Veterinary", "Physiotherapy"]
    },
    "creative_artistic": {
        "description": "Students with artistic talents and creative thinking",
        "suitable_streams": ["Arts", "Design", "Media"],
        "career_paths": ["Graphic Design", "Fashion Design", "Architecture", "Journalism", "Film Making", "Fine Arts"]
    },
    "business_management": {
        "description": "Students interested in business, finance, and management",
        "suitable_streams": ["Commerce", "Management"],
        "career_paths": ["MBA", "CA", "Banking", "Marketing", "Entrepreneurship", "Finance"]
    },
    "social_service": {
        "description": "Students interested in social issues and helping society",
        "suitable_streams": ["Arts", "Social Work", "Law"],
        "career_paths": ["Civil Services", "NGO Work", "Teaching", "Social Work", "Law", "Public Policy"]
    },
    "technical_practical": {
        "description": "Students who prefer hands-on work and technical skills",
        "suitable_streams": ["Polytechnic", "ITI", "Vocational"],
        "career_paths": ["Technician", "Skilled Worker", "Technical Assistant", "Craftsman"]
    }
}

print("Tamil Nadu education data created!")
print("Entrance exams data created!")
print("Career interest mapping created!")
print("\nTotal data categories now:", len(indian_education_data) + len(tamil_nadu_education) + 2)