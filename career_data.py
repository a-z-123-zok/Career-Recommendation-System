"""Career dataset: every career is a dictionary inside one list."""

SKILLS = ["Problem Solving", "Communication", "Creativity", "Mathematics", "Programming",
          "Designing", "Statistics", "Networking", "Security", "Writing", "Biology",
          "Leadership", "Analytical Thinking", "Teamwork", "Research"]
INTERESTS = ["Technology", "Healthcare", "Business", "Arts", "Teaching", "Finance", "Science"]
WORK_STYLES = ["Office Work", "Remote Work", "Team-Based Work", "Creative Work", "Field Work"]
SUBJECTS = ["Mathematics", "Computer Science", "Physics", "Chemistry", "Biology", "English",
            "Economics", "Accounting", "Art & Design", "Business Studies", "Statistics", "Education"]
QUALIFICATIONS = ["Matric / O-Level", "Intermediate / A-Level", "Bachelor's (in progress)",
                  "Bachelor's", "Master's", "Other"]


def _c(name, cat, desc, skills, subjects, interests, styles, resp, edu, scope):
    return {"name": name, "category": cat, "description": desc, "skills": skills,
            "subjects": subjects, "interests": interests, "styles": styles,
            "responsibilities": resp, "education": edu, "scope": scope}


CAREERS = [
    _c("Data Scientist", "Technology",
       "Analyzes large datasets to find patterns and solve business problems.",
       ["Programming", "Mathematics", "Statistics", "Analytical Thinking", "Problem Solving"],
       ["Mathematics", "Statistics", "Computer Science"], ["Technology", "Business", "Science"],
       ["Remote Work", "Office Work"],
       ["Clean and prepare data", "Build predictive models", "Visualize and present findings"],
       "Bachelor's or Master's in Data Science, Statistics, Computer Science or Mathematics",
       "Very high demand across finance, health, retail and AI industries."),
    _c("AI Engineer", "Technology",
       "Designs, trains and deploys machine learning systems and intelligent applications.",
       ["Programming", "Mathematics", "Problem Solving", "Research", "Statistics"],
       ["Computer Science", "Mathematics", "Physics"], ["Technology", "Science"],
       ["Remote Work", "Team-Based Work"],
       ["Develop ML models", "Deploy models to production", "Evaluate and improve accuracy"],
       "Bachelor's or Master's in Computer Science, AI or a related field",
       "One of the fastest-growing fields, with roles in every major industry."),
    _c("Web Developer", "Technology",
       "Builds websites and web applications that people use every day.",
       ["Programming", "Designing", "Problem Solving", "Creativity", "Teamwork"],
       ["Computer Science", "Art & Design"], ["Technology", "Arts", "Business"],
       ["Remote Work", "Creative Work"],
       ["Build responsive interfaces", "Develop server-side logic", "Test and maintain sites"],
       "Diploma or Bachelor's in Computer Science, or a strong project portfolio",
       "Steady demand, strong freelance and remote opportunities."),
    _c("Doctor", "Healthcare",
       "Diagnoses illnesses, treats patients and promotes public health.",
       ["Biology", "Communication", "Analytical Thinking", "Problem Solving", "Research"],
       ["Biology", "Chemistry", "Physics"], ["Healthcare", "Science"],
       ["Field Work", "Team-Based Work"],
       ["Examine and diagnose patients", "Prescribe treatment", "Keep medical records"],
       "MBBS / MD (medical degree) followed by residency and licensing",
       "Always in demand, with many specializations and research paths."),
    _c("Graphic Designer", "Arts",
       "Creates visual concepts for brands, media, products and publications.",
       ["Creativity", "Designing", "Communication", "Writing"],
       ["Art & Design", "English"], ["Arts", "Business"],
       ["Creative Work", "Remote Work"],
       ["Design logos, layouts and graphics", "Meet client briefs", "Prepare print and digital assets"],
       "Diploma or Bachelor's in Graphic Design, Fine Arts or Multimedia",
       "Growing demand in advertising, UI design, branding and social media."),
    _c("Digital Marketer", "Business",
       "Promotes brands and products online through content, ads, social media and analytics.",
       ["Communication", "Creativity", "Writing", "Analytical Thinking", "Leadership"],
       ["Business Studies", "English", "Economics"], ["Business", "Arts", "Technology"],
       ["Remote Work", "Team-Based Work", "Creative Work"],
       ["Plan and run campaigns", "Track performance metrics", "Create engaging content"],
       "Bachelor's in Marketing, Business or Media; certifications are valuable",
       "Rapid growth as businesses move online; strong freelance market."),
    _c("Cybersecurity Analyst", "Technology",
       "Protects systems, networks and data from attacks and breaches.",
       ["Security", "Networking", "Problem Solving", "Analytical Thinking", "Programming"],
       ["Computer Science", "Mathematics"], ["Technology"],
       ["Office Work", "Team-Based Work"],
       ["Monitor networks for threats", "Respond to incidents", "Run vulnerability assessments"],
       "Bachelor's in Computer Science or Cybersecurity; certifications such as Security+ or CEH",
       "Severe global talent shortage, so job security and salaries are high."),
    _c("Software Engineer", "Technology",
       "Designs, writes and maintains software systems and applications.",
       ["Programming", "Problem Solving", "Teamwork", "Mathematics", "Analytical Thinking"],
       ["Computer Science", "Mathematics"], ["Technology"],
       ["Remote Work", "Team-Based Work", "Office Work"],
       ["Write and review code", "Design software architecture", "Fix bugs and ship updates"],
       "Bachelor's in Computer Science or Software Engineering",
       "Consistently high demand and strong global and remote opportunities."),
    _c("Accountant", "Finance",
       "Manages financial records, taxes, audits and reporting for people and organizations.",
       ["Mathematics", "Analytical Thinking", "Communication", "Problem Solving"],
       ["Accounting", "Economics", "Mathematics", "Business Studies"], ["Finance", "Business"],
       ["Office Work"],
       ["Maintain financial records", "Prepare taxes and statements", "Audit accounts"],
       "Bachelor's in Accounting or Commerce; ACCA, CA or CPA qualification",
       "Stable demand in every industry, with a path to CFO roles."),
    _c("Teacher", "Education",
       "Educates and mentors students, helping them build knowledge and confidence.",
       ["Communication", "Leadership", "Teamwork", "Creativity", "Research"],
       ["Education", "English", "Mathematics"], ["Teaching", "Science"],
       ["Team-Based Work", "Field Work"],
       ["Plan and deliver lessons", "Assess student progress", "Support student growth"],
       "Bachelor's in Education or a subject degree plus a teaching certificate",
       "Steady demand, with growth in online teaching and educational technology."),
]


def get_career(name):
    """Return one career dictionary by name (or None)."""
    for career in CAREERS:
        if career["name"] == name:
            return career
    return None


def search_careers(query):
    """Case-insensitive search across name, category, skills, subjects and description."""
    q = query.strip().lower()
    if not q:
        return CAREERS
    found = []
    for c in CAREERS:
        blob = " ".join([c["name"], c["category"], c["description"]] + c["skills"] + c["subjects"]).lower()
        if q in blob:
            found.append(c)
    return found
