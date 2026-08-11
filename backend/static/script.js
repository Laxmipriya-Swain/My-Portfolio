const fallbackProjectData = [
  {
    title: "AnswerEvaluationEngine-Uptoskills",
    description: "AI-powered evaluation and answer-processing project published under the UpToSkills portfolio workstream.",
    tech_stack: ["Python", "AI", "Evaluation"],
    github_link: "https://github.com/Laxmipriya-Swain/AnswerEvaluationEngine-Uptoskills",
    demo_link: "https://github.com/Laxmipriya-Swain/AnswerEvaluationEngine-Uptoskills",
    project_link: "https://github.com/Laxmipriya-Swain/AnswerEvaluationEngine-Uptoskills"
  },
  {
    title: "Face_Count_Detection",
    description: "Computer vision project focused on image/computer-vision object counting and analysis workflows.",
    tech_stack: ["Python", "OpenCV", "Computer Vision"],
    github_link: "https://github.com/Laxmipriya-Swain/Face_Count_Detection",
    demo_link: "https://github.com/Laxmipriya-Swain/Face_Count_Detection",
    project_link: "https://github.com/Laxmipriya-Swain/Face_Count_Detection"
  },
  {
    title: "Idempotent-Operations",
    description: "Backend-oriented project around safe, repeatable operation design and operational reliability patterns.",
    tech_stack: ["Python", "Backend", "API"],
    github_link: "https://github.com/Laxmipriya-Swain/Idempotent-Operations",
    demo_link: "https://github.com/Laxmipriya-Swain/Idempotent-Operations",
    project_link: "https://github.com/Laxmipriya-Swain/Idempotent-Operations"
  },
  {
    title: "intelliview-orchestrator",
    description: "An intelligent orchestration/research workflow project that aligns with AI automation and software orchestration.",
    tech_stack: ["Python", "AI", "Automation"],
    github_link: "https://github.com/Laxmipriya-Swain/intelliview-orchestrator",
    demo_link: "https://github.com/Laxmipriya-Swain/intelliview-orchestrator",
    project_link: "https://github.com/Laxmipriya-Swain/intelliview-orchestrator"
  },
  {
    title: "Python-project",
    description: "General Python development project covering practical coding and implementation patterns.",
    tech_stack: ["Python", "Development"],
    github_link: "https://github.com/Laxmipriya-Swain/Python-project",
    demo_link: "https://github.com/Laxmipriya-Swain/Python-project",
    project_link: "https://github.com/Laxmipriya-Swain/Python-project"
  },
  {
    title: "Symptom-checker",
    description: "Symptom-checking web/application portfolio project connected to AI-assisted healthcare decision support ideas.",
    tech_stack: ["Python", "Flask", "AI", "Health"],
    github_link: "https://github.com/Laxmipriya-Swain/Symptom-checker",
    demo_link: "https://github.com/Laxmipriya-Swain/Symptom-checker",
    project_link: "https://github.com/Laxmipriya-Swain/Symptom-checker"
  },
  {
    title: "VisionFace-AI",
    description: "Face detection and recognition system built around vision, image processing, and AI detection workflows.",
    tech_stack: ["Python", "OpenCV", "Computer Vision", "AI"],
    github_link: "https://github.com/Laxmipriya-Swain/VisionFace-AI",
    demo_link: "https://github.com/Laxmipriya-Swain/VisionFace-AI",
    project_link: "https://github.com/Laxmipriya-Swain/VisionFace-AI"
  }
];

const fallbackCertificationData = [
  {
    title: "Generative AI",
    issuer: "Central Tool Room & Training Centre (Govt. of India)",
    period: "June 2026",
    serial_no: "4444776",
    certificate_image: "/static/certificates/genai.jpg",
    certificate_url: "/static/certificates/genai.jpg",
    credential_url: "https://www.linkedin.com/in/laxmipriya-swain",
    category: "GenAI"
  },
  {
    title: "AI/ML Developer Track",
    issuer: "Portfolio Credential",
    period: "2026",
    serial_no: "AI-ML-01",
    certificate_image: "/static/certificates/genai.jpg",
    certificate_url: "/static/certificates/genai.jpg",
    credential_url: "https://www.linkedin.com/in/laxmipriya-swain",
    category: "AI/ML"
  }
];

function getProjectLinks(project) {
  const github = project.github_link || project.github || project.project_link || '#';
  const demo = project.demo_link || project.live_demo || project.project_link || '#';
  const projectLink = project.project_link || project.github_link || project.demo_link || '#';

  return {
    github,
    demo,
    projectLink
  };
}

function renderProjects(projectData = fallbackProjectData) {
  const projectsGrid = document.getElementById('projects-grid');
  if (!projectsGrid) return;

  projectsGrid.innerHTML = projectData.map((project) => {
    const links = getProjectLinks(project);

    return `<article class="project-card">
      <h3>${project.title}</h3>
      <p>${project.description}</p>
      <div class="tech-row">
        ${(project.tech_stack || []).map((tech) => `<span class="tech-pill">${tech}</span>`).join('')}
      </div>
      <div class="project-links">
        <a href="${links.github}" target="_blank" rel="noopener">GitHub</a>
        <a href="${links.demo}" target="_blank" rel="noopener">Live Demo</a>
        <a href="${links.projectLink}" target="_blank" rel="noopener">Project</a>
      </div>
    </article>`;
  }).join('');
}

function renderCertifications(certificationData = fallbackCertificationData) {
  const certificationList = document.getElementById('certification-list');
  if (!certificationList) return;

  if (!Array.isArray(certificationData) || certificationData.length === 0) {
    certificationList.innerHTML = '';
    return;
  }

  certificationList.innerHTML = certificationData.map((certification, index) => {
    const certificateImage = certification.certificate_image || certification.image || '/static/certificates/genai.jpg';
    const certificateUrl = certification.certificate_url || certification.certificate_link || certificateImage;
    const credentialUrl = certification.credential_url || certification.url || certification.certificate_url || '#';

    const featuredClass = index === 0 ? 'cert-card cert-featured' : 'cert-card';

    return `<article class="${featuredClass}">
      <div class="cert-card-top">
        <div>
          <span class="cert-badge">Certification</span>
          <h3>${certification.title || 'Certification'}</h3>
        </div>
        <span class="cert-status">Verified</span>
      </div>
      <div class="issuer">${certification.issuer || 'Certification Issuer'}</div>
      <div class="period-row">
        <span class="period">${certification.period || 'Certification Period'}</span>
        <span class="serial">Serial No: ${certification.serial_no || 'N/A'}</span>
      </div>
      <div class="certificate-layout">
        <div class="certificate-copy">
          <p class="soft-text">Focus area: applied capability, learning outcomes, and verified technical growth.</p>
          <a class="btn btn-cert" href="${certificateUrl}" target="_blank" rel="noopener">Open Certificate</a>
          <a class="btn btn-secondary" href="${credentialUrl}" target="_blank" rel="noopener">View Credential</a>
        </div>
        <div class="certificate-image-wrap">
          <img class="certificate-image" src="${certificateImage}" alt="${certification.title || 'Certification'} Certificate" onerror="this.src='/static/images/certificate-placeholder.png'" />
        </div>
      </div>
    </article>`;
  }).join('');
}

async function submitContactForm(event) {
  event.preventDefault();

  const form = event.target;
  const formData = new FormData(form);
  const payload = {
    name: formData.get('name'),
    email: formData.get('email'),
    message: formData.get('message')
  };

  const status = document.getElementById('form-status');

  try {
    const response = await fetch('/api/contact', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(payload)
    });

    const result = await response.json();

    if (!response.ok) {
      throw new Error(result.message || 'Please try again.');
    }

    status.textContent = result.message || 'Message sent successfully.';
    form.reset();
  } catch (error) {
    status.textContent = error.message;
  }
}

async function initPortfolio() {
  let projects = fallbackProjectData;
  let certifications = fallbackCertificationData;

  try {
    const projectResponse = await fetch('/api/projects');
    if (projectResponse.ok) {
      projects = await projectResponse.json();
    }
  } catch (error) {
    console.warn('Projects API is unavailable, using fallback data.', error);
  }

  try {
    const certificationResponse = await fetch('/api/certifications');
    if (certificationResponse.ok) {
      certifications = await certificationResponse.json();
    }
  } catch (error) {
    console.warn('Certification API is unavailable, using fallback data.', error);
  }

  renderProjects(projects);
  renderCertifications(certifications);

  const form = document.getElementById('contact-form');
  if (form) {
    form.addEventListener('submit', submitContactForm);
  }
}

window.addEventListener('DOMContentLoaded', initPortfolio);
