"""
======================================================================================
JOB ROLES CONFIGURATION - Master Database of Job Roles and Requirements
======================================================================================

PURPOSE:
    Provides a comprehensive database of job roles across multiple industries and fields.
    Each role includes required skills, recommended skills, job description, and resume sections.
    This data is used to:
    1. Provide skill matching suggestions
    2. Generate job-specific resume recommendations
    3. Suggest relevant courses and resources
    4. Filter resumes by role
    5. Display job requirements to users

STRUCTURE:
    Hierarchical dictionary: Category → Job Role → Requirements

    Example: 
        skill_match = JOB_ROLES["Software Development"]["Frontend Developer"]["required_skills"]
        Returns: ["HTML", "CSS", "JavaScript", "React", ...]

DATA ORGANIZATION:

1. REQUIRED_SKILLS: Core technical skills needed for the role
   - Used for ATS keyword matching
   - Used to identify skill gaps
   - Minimum competency level expected

2. RECOMMENDED_SKILLS: Nice-to-have skills that enhance candidacy
   - Technical: Programming languages, frameworks, tools
   - Soft: Communication, leadership, teamwork, etc.
   - Languages: Programming languages, human languages

3. DESCRIPTION: What the role entails (1-2 sentences)
   - Used for job search filters
   - Used in recommendations
   - Helps users understand the role

4. SECTIONS: Resume sections most important for this role
   - Helps prioritize what to include
   - Guides resume building process
   - Ensures relevant content for hiring managers

5. ROLE_LEVEL: Seniority level (optional)
   - Entry, Mid, Senior, Lead, Principal
   - Helps match experience requirements

CATEGORIES INCLUDED:
- Software Development and Engineering
- Data Science and Analytics
- Business and Management
- Design and UX
- Marketing and Content
- Sales and Business Development
- Finance and Accounting
- Healthcare and Life Sciences
- Education and Training
- Creative and Media
- Human Resources
- Operations and Supply Chain
- [And more...]

USAGE IN APPLICATION:

1. In Resume Analyzer (utils/resume_analyzer.py):
   - calculate_keyword_match() uses required_skills
   - compare_resume_to_role() uses all fields
   - Generates role-specific suggestions

2. In Dashboard (dashboard/dashboard.py):
   - Shows most common roles in analyzed resumes
   - Displays in-demand skills by role

3. In Job Search (jobs/job_search.py):
   - Filters jobs by role
   - Provides role suggestions
   - Shows skill requirements

4. In Resume Builder (utils/resume_builder.py):
   - Provides skill suggestions
   - Recommends sections to include
   - Tailors resume content to role

5. In Courses (config/courses.py):
   - Matches courses to job requirements
   - Suggests learning paths

ADDING NEW ROLES:

To add a new job role:
1. Find or create the category (use existing if possible)
2. Add role with this structure:
   
   "New Role": {
        "required_skills": ["skill1", "skill2", ...],
        "description": "What this role does",
        "sections": ["Section1", "Section2", ...],
        "recommended_skills": {
            "technical": ["tech1", "tech2", ...],
            "soft": ["soft_skill1", "soft_skill2", ...],
            "languages": ["language1", "language2", ...]
        }
    }

3. Use consistent skill naming
4. Keep descriptions concise
5. Ensure sections are realistic (3-5 key sections)

SKILL NAMING CONVENTIONS:
- Use common terms professionals know
- Full names, not abbreviations (JavaScript not JS)
- Capitalize properly (Python, AWS, REST APIs)
- Be specific (React not just "Frontend Frameworks")
- Include version if relevant (Python 3, Java 8+)

BENEFITS:
- Provides data-driven resume recommendations
- Helps users understand role requirements
- Enables intelligent skill gap analysis
- Powers job search and career exploration
- Improves resume ATS compatibility
"""

JOB_ROLES = {
    "Software Development and Engineering": {
        "Frontend Developer": {
            "required_skills": ["HTML", "CSS", "JavaScript", "React", "Angular", "Vue.js", "UI/UX", "Responsive Design"],
            "description": "Create user interfaces and implement visual elements",
            "sections": ["Technical Skills", "Projects", "Work Experience", "Education"],
            "recommended_skills": {
                "technical": ["HTML5", "CSS3", "JavaScript", "React/Angular/Vue", "TypeScript", "Git"],
                "soft": ["Communication", "Problem-solving", "Attention to detail", "Creativity"]
            }
        },
        "Backend Developer": {
            "required_skills": ["Python", "Java", "Node.js", "SQL", "APIs", "Django", "Flask", "Database Design"],
            "description": "Build server-side logic and databases",
            "sections": ["Technical Skills", "System Architecture", "Work Experience", "Education"],
            "recommended_skills": {
                "technical": ["Python/Java/Node.js", "SQL", "RESTful APIs", "Microservices", "Docker"],
                "soft": ["Analytical thinking", "Problem-solving", "Team collaboration"]
            }
        },
        "Full Stack Developer": {
            "required_skills": ["Frontend Tech", "Backend Tech", "Databases", "DevOps", "System Design", "APIs"],
            "description": "Handle both client and server-side development",
            "sections": ["Technical Skills", "Full Stack Projects", "Work Experience", "Education"],
            "recommended_skills": {
                "technical": ["Frontend & Backend technologies", "Database design", "API development", "DevOps"],
                "soft": ["Versatility", "Project management", "Communication"]
            }
        },
        "Mobile App Developer": {
            "required_skills": ["Swift", "Kotlin", "React Native", "Flutter", "Mobile UI/UX", "App Store Deployment"],
            "description": "Develop mobile applications for iOS and Android platforms",
            "sections": ["Technical Skills", "Mobile Projects", "Work Experience", "Education"],
            "recommended_skills": {
                "technical": ["iOS/Android Development", "Cross-platform frameworks", "Mobile UI/UX", "App Performance"],
                "soft": ["User-centric thinking", "Problem-solving", "Attention to detail"]
            }
        },
        "Game Developer": {
            "required_skills": ["Unity", "Unreal Engine", "C++", "C#", "3D Graphics", "Game Physics"],
            "description": "Create engaging and interactive games",
            "sections": ["Technical Skills", "Game Projects", "Work Experience", "Education"],
            "recommended_skills": {
                "technical": ["Game Engines", "Graphics Programming", "Physics Simulation", "Multiplayer"],
                "soft": ["Creativity", "Problem-solving", "Team collaboration"]
            }
        }
    },
    "Data Science and Analytics": {
        "Data Scientist": {
            "required_skills": ["Python", "R", "Machine Learning", "Statistics", "SQL", "Deep Learning"],
            "description": "Analyze complex data sets to find patterns",
            "sections": ["Technical Skills", "Projects", "Research", "Education"],
            "recommended_skills": {
                "technical": ["Python", "R", "Machine Learning", "Statistical Analysis", "Big Data"],
                "soft": ["Analytical thinking", "Research", "Problem-solving"]
            }
        },
        "Data Analyst": {
            "required_skills": ["SQL", "Excel", "Python", "Data Visualization", "Statistics"],
            "description": "Transform data into insights",
            "sections": ["Technical Skills", "Analysis Projects", "Work Experience", "Education"],
            "recommended_skills": {
                "technical": ["SQL", "Excel", "Python", "Tableau/Power BI", "Statistical Analysis"],
                "soft": ["Data interpretation", "Communication", "Attention to detail"]
            }
        },
        "Machine Learning Engineer": {
            "required_skills": ["Python", "TensorFlow", "PyTorch", "MLOps", "Deep Learning"],
            "description": "Build and deploy machine learning models",
            "sections": ["Technical Skills", "ML Projects", "Work Experience", "Education"],
            "recommended_skills": {
                "technical": ["Machine Learning", "Deep Learning", "MLOps", "Model Deployment"],
                "soft": ["Research", "Problem-solving", "Critical thinking"]
            }
        }
    },
    "Cloud Computing and DevOps": {
        "Cloud Architect": {
            "required_skills": ["AWS", "Azure", "GCP", "Infrastructure as Code", "Security"],
            "description": "Design and manage cloud infrastructure",
            "sections": ["Technical Skills", "Cloud Projects", "Work Experience", "Certifications"],
            "recommended_skills": {
                "technical": ["Cloud Platforms", "Security", "Networking", "Cost Optimization"],
                "soft": ["Strategic thinking", "Problem-solving", "Communication"]
            }
        },
        "DevOps Engineer": {
            "required_skills": ["Docker", "Kubernetes", "CI/CD", "Automation", "Monitoring"],
            "description": "Implement DevOps practices and tools",
            "sections": ["Technical Skills", "DevOps Projects", "Work Experience", "Education"],
            "recommended_skills": {
                "technical": ["Containerization", "Orchestration", "CI/CD", "Infrastructure as Code"],
                "soft": ["Automation mindset", "Problem-solving", "Team collaboration"]
            }
        },
        "Site Reliability Engineer": {
            "required_skills": ["Linux", "Monitoring", "Automation", "Performance Tuning", "Incident Response"],
            "description": "Ensure system reliability and performance",
            "sections": ["Technical Skills", "SRE Projects", "Work Experience", "Education"],
            "recommended_skills": {
                "technical": ["System Administration", "Monitoring", "Automation", "Incident Management"],
                "soft": ["Problem-solving", "Communication", "Critical thinking"]
            }
        }
    },
    "Cybersecurity": {
        "Security Analyst": {
            "required_skills": ["Network Security", "Threat Detection", "Security Tools", "Incident Response"],
            "description": "Monitor and protect against security threats",
            "sections": ["Technical Skills", "Security Projects", "Work Experience", "Certifications"],
            "recommended_skills": {
                "technical": ["Security Tools", "Threat Analysis", "Incident Response", "Compliance"],
                "soft": ["Analytical thinking", "Attention to detail", "Communication"]
            }
        },
        "Penetration Tester": {
            "required_skills": ["Ethical Hacking", "Security Tools", "Network Security", "Web Security"],
            "description": "Test systems for security vulnerabilities",
            "sections": ["Technical Skills", "Security Projects", "Work Experience", "Certifications"],
            "recommended_skills": {
                "technical": ["Penetration Testing", "Security Tools", "Vulnerability Assessment"],
                "soft": ["Ethical mindset", "Problem-solving", "Report writing"]
            }
        }
    },
    "UI/UX Design": {
        "UI Designer": {
            "required_skills": ["Figma", "Adobe XD", "Visual Design", "Typography", "Color Theory"],
            "description": "Create beautiful user interfaces",
            "sections": ["Design Skills", "Portfolio", "Work Experience", "Education"],
            "recommended_skills": {
                "technical": ["Design Tools", "Visual Design", "Prototyping", "Design Systems"],
                "soft": ["Creativity", "Attention to detail", "User empathy"]
            }
        },
        "UX Designer": {
            "required_skills": ["User Research", "Wireframing", "Prototyping", "Usability Testing"],
            "description": "Design user experiences and flows",
            "sections": ["Design Skills", "Case Studies", "Work Experience", "Education"],
            "recommended_skills": {
                "technical": ["Research Methods", "Information Architecture", "User Testing"],
                "soft": ["Empathy", "Communication", "Problem-solving"]
            }
        }
    },
    "Project Management": {
        "Project Manager": {
            "required_skills": ["Project Planning", "Agile", "Scrum", "Risk Management", "Stakeholder Management"],
            "description": "Lead and manage project delivery",
            "sections": ["Management Skills", "Project History", "Work Experience", "Certifications"],
            "recommended_skills": {
                "technical": ["Project Management Tools", "Agile Methodologies", "Budgeting"],
                "soft": ["Leadership", "Communication", "Problem-solving"]
            }
        },
        "Product Manager": {
            "required_skills": ["Product Strategy", "Market Research", "User Stories", "Roadmapping"],
            "description": "Define and drive product vision",
            "sections": ["Product Skills", "Product Launches", "Work Experience", "Education"],
            "recommended_skills": {
                "technical": ["Product Management Tools", "Analytics", "Market Research"],
                "soft": ["Strategic thinking", "Communication", "Leadership"]
            }
        }
    }
}