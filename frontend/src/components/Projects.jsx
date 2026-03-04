export default function Projects({ projects }) {
  if (!projects?.length) return null

  return (
    <section id="projects">
      <h2>Projets</h2>
      <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
        {projects.map((project) => (
          <article
            key={project.id}
            style={{
              padding: '1.5rem',
              background: 'var(--surface)',
              borderRadius: 'var(--radius)',
              border: '1px solid var(--border)',
            }}
          >
            <h3 style={{ marginBottom: '0.5rem', fontSize: '1.15rem' }}>{project.title}</h3>
            <p style={{ color: 'var(--text-muted)', marginBottom: '0.75rem', fontSize: '0.95rem' }}>
              {project.description}
            </p>
            {project.technologies?.length > 0 && (
              <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem', marginBottom: '0.75rem' }}>
                {project.technologies.map((tech, i) => (
                  <span
                    key={i}
                    style={{
                      padding: '0.2rem 0.5rem',
                      background: 'var(--surface2)',
                      borderRadius: 6,
                      fontSize: '0.8rem',
                    }}
                  >
                    {tech}
                  </span>
                ))}
              </div>
            )}
            {project.link && project.link !== '#' && (
              <a href={project.link} target="_blank" rel="noopener noreferrer">
                Voir le projet →
              </a>
            )}
          </article>
        ))}
      </div>
    </section>
  )
}
