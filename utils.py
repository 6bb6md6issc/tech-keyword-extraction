import re
import pandas as pd

tech_keywords = {
    "python", "java", "c++", "c#", "javascript", "typescript", "react",
    "angular", "node.js", "flask", "django", ".net",
    "html", "css", "mysql", "postgresql", "pandas", "numpy", "matplotlib",
    "mongodb", "docker", "kubernetes", "aws", "azure", "gcp", "git", 
    "gitlab", "github actions", "jenkins", "unity", "fastapi",
    "spring boot", "spring cloud", "kafka", "prometheus", "grafana",
    "scikit-learn", "pytorch", "tensorflow"
}


acronym2tech = {
    # Language Variants
    "py": "python",
    "python3": "python",
    "python": "python",
    "java": "java",
    "c++": "c++",
    "cpp": "c++",
    "c#": "c#",
    "c sharp": "c#",
    "js": "javascript",
    "javascript": "javascript",
    "ts": "typescript",
    "typescript": "typescript",
    "go": "go",
    "scala": "scala",
    "rust": "rust",

    # Frontend/Frameworks
    "react": "react",
    "reactjs": "react",
    "react.js": "react",
    "angular": "angular",
    "node.js": "nodejs",
    "nodejs": "nodejs",
    "node": "nodejs",

    # Web Frameworks
    "flask": "flask",
    "django": "django",
    ".net": ".net",
    "dotnet": ".net",
    "asp.net": ".net",

    # Web Basics
    "html": "html",
    "html5": "html",
    "css": "css",
    "css3": "css",

    # Databases
    "sql" : "sql",
    "mysql": "mysql",
    "postgres": "postgresql",
    "postgresql": "postgresql",
    "mongodb": "mongodb",
    "dynamodb": "aws",

    # Python Libraries
    "pandas": "pandas",
    "numpy": "numpy",
    "matplotlib": "matplotlib",

    # DevOps / Infra
    "docker": "docker",
    "k8s": "kubernetes",
    "kubernetes": "kubernetes",
    "aws": "aws",
    "amazon web services": "aws",
    "azure": "azure",
    "gcp": "gcp",
    "google cloud": "gcp",
    "git": "git",
    "gitlab": "gitlab",
    "github actions": "github actions",
    "jenkins": "jenkins",
    "ec2": "aws",
    "ecs": "aws",
    "lambda": "aws",

    # Game / Graphics
    "unity": "unity",
    "unity3d": "unity",

    # Web APIs
    "fastapi": "fastapi",

    # Java Backend
    "spring boot": "spring boot",
    "spring": "spring boot",
    "spring cloud": "spring cloud",

    # Data / Infra Tools
    "kafka": "kafka",
    "prometheus": "prometheus",
    "grafana": "grafana",

    # ML / AI
    "sci-kit-learn": "scikit-learn",
    "scikit learn": "scikit-learn",
    "scikit-learn": "scikit-learn",
    "sklearn": "scikit-learn",
    "pytorch": "pytorch",
    "torch": "pytorch",
    "tensorflow": "tensorflow",
    "tf": "tensorflow",
    "tensor": "tensorflow",

    # Testing
    "selenium": "selenium",
    "junit": "junit",
    "junit5": "junit",
    "mockito": "mockito",
    "playwright": "playwright",
    "jest": "jest",
    "jmeter": "jmeter",
    "pytest": "pytest",
    "python test": "pytest",
    "python testing": "pytest"
}

def extract_technologies(text, tech_keywords):
    text_lower = str(text).lower()
    found = set()
    for variant in acronym2tech:
        pattern = r"\b" + re.escape(variant) + r"\b"
        if re.search(pattern, text_lower):
            found.add(acronym2tech[variant])
    return list(found)

def parse_job_file(input_csv, output_csv, text_column="job_skills"):
    df = pd.read_csv(input_csv)
    df["extracted_technologies"] = df[text_column].apply(lambda x: extract_technologies(x, acronym2tech))
    df.to_csv(output_csv, index=False)
    print(f"Parsed data saved to: {output_csv}")

parse_job_file("postings.csv", "processed_postings.csv")

# jd = "Java, Python, SQL, Node, Go, Scala, AWS, GCP, Azure, Agile, Open source frameworks"
# print(extract_technologies(jd, acronym2tech))