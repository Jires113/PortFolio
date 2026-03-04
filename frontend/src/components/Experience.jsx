export default function Experience({ experience }) {
  if (!experience?.length) return null

  return (
    <section id="experience">
      <h2>Expérience</h2>
      <div style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
        {experience.map((exp, i) => (
          <div
            key={i}
            style={{
              padding: '1.25rem',
              background: 'var(--surface)',
              borderRadius: 'var(--radius)',
              borderLeft: '3px solid var(--accent)',
            }}
          >
            <h3 style={{ fontSize: '1.1rem', marginBottom: '0.25rem' }}>{exp.title}</h3>
            <p style={{ color: 'var(--accent)', fontSize: '0.9rem', marginBottom: '0.5rem' }}>
              {exp.company} · {exp.period}
            </p>
            {exp.description && (
              <p style={{ color: 'var(--text-muted)', fontSize: '0.95rem' }}>{exp.description}</p>
            )}
          </div>
        ))}
      </div>
    </section>
  )
}
