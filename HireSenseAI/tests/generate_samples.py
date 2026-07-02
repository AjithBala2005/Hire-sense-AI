import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def create_resume_pdf(filename, name, skills, experience, education):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    
    y = height - 50
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, name)
    y -= 20
    
    c.setFont("Helvetica", 10)
    c.drawString(50, y, f"Email: {name.lower().replace(' ', '.')}@example.com | Phone: 555-123-4567")
    y -= 30
    
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Skills")
    y -= 15
    c.setFont("Helvetica", 10)
    c.drawString(50, y, skills)
    y -= 30
    
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Experience")
    y -= 15
    c.setFont("Helvetica", 10)
    # Textwrap simple implementation
    for line in experience.split('\n'):
        c.drawString(50, y, line)
        y -= 15
    y -= 15
    
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Education")
    y -= 15
    c.setFont("Helvetica", 10)
    c.drawString(50, y, education)
    
    c.save()

def main():
    print("Generating sample resumes...")
    
    create_resume_pdf(
        "data/sample_resumes/alice_smith.pdf",
        "Alice Smith",
        "Python, FastAPI, Machine Learning, SQL, AWS, Docker",
        "Senior Data Scientist at TechCorp (2020-Present)\n- Built recommendation systems using PyTorch.\n- Deployed models using FastAPI and Docker.",
        "M.S. Computer Science, Stanford University"
    )
    
    create_resume_pdf(
        "data/sample_resumes/bob_jones.pdf",
        "Bob Jones",
        "JavaScript, React, Node.js, HTML, CSS",
        "Frontend Developer at WebShop (2021-Present)\n- Developed responsive web applications using React.\n- Improved page load speed by 30%.",
        "B.S. Computer Science, State University"
    )
    
    create_resume_pdf(
        "data/sample_resumes/charlie_brown.pdf",
        "Charlie Brown",
        "Python, Django, PostgreSQL, Git",
        "Backend Developer at StartUp (2019-2022)\n- Maintained REST APIs using Django REST Framework.\n- Managed database migrations.",
        "B.A. Information Systems, City College"
    )
    
    print("Generating sample JD...")
    os.makedirs("data/sample_jds", exist_ok=True)
    with open("data/sample_jds/senior_python_dev.txt", "w") as f:
        f.write("Job Title: Senior Python Developer\n\n")
        f.write("We are looking for a Senior Python Developer with strong backend skills.\n")
        f.write("Required Skills: Python, FastAPI, SQL, Docker, AWS, Machine Learning concepts.\n")
        f.write("Experience: 3+ years building scalable APIs and deploying machine learning models.\n")
        
    print("Done!")

if __name__ == "__main__":
    main()
