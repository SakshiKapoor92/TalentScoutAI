"""
Synonym Matcher

Maps recruiter terminology to standardized skills.

Example:
Containerization  -> Docker
K8s               -> Kubernetes
Amazon Web Services -> AWS
"""

import re


SKILL_SYNONYMS = {

    "Docker": [
        "docker",
        "container",
        "containers",
        "containerization",
        "dockerized"
    ],

    "Kubernetes": [
        "kubernetes",
        "k8s",
        "kube"
    ],

    "AWS": [
        "aws",
        "amazon web services"
    ],

    "Azure": [
        "azure",
        "microsoft azure"
    ],

    "GCP": [
        "gcp",
        "google cloud",
        "google cloud platform"
    ],

    "REST API": [
        "rest",
        "rest api",
        "restful api",
        "restful apis",
        "backend api",
        "backend apis"
    ],

    "Microservices": [
        "microservice",
        "microservices"
    ],

    "CI/CD": [
        "ci/cd",
        "cicd",
        "continuous integration",
        "continuous deployment"
    ],

    "Java": [
        "java",
        "j2ee",
        "jvm"
    ],

    "Spring Boot": [
        "spring",
        "spring boot"
    ],

    "JavaScript": [
        "javascript",
        "js"
    ],

    "Node.js": [
        "node",
        "nodejs",
        "node.js"
    ],

    "Python": [
        "python",
        "py"
    ],

    "SQL": [
        "sql",
        "mysql",
        "postgresql",
        "oracle sql"
    ],

    "Machine Learning": [
        "machine learning",
        "ml"
    ],

    "Artificial Intelligence": [
        "artificial intelligence",
        "ai"
    ]
}


class SynonymMatcher:

    @staticmethod
    def extract_skills(text: str):

        if not text:
            return []

        text = text.lower()

        detected = []

        for standard_skill, aliases in SKILL_SYNONYMS.items():

            for alias in aliases:

                pattern = r"\b" + re.escape(alias.lower()) + r"\b"

                if re.search(pattern, text):

                    detected.append(standard_skill)
                    break

        return sorted(list(set(detected)))