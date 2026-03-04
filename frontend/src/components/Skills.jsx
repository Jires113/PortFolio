export default function Skills({ skills }) {
  if (!skills?.length) return null

  const byCategory = skills.reduce((acc, s) => {
    const cat = s.category || 'Autre'
    if (!acc[cat]) acc[cat] = []
    acc[cat].push(s)
    return acc
  }, {})

  return (
    <section id="skills">
      <h2>Compétences</h2>
      <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
        {Object.entries(byCategory).map(([category, items]) => (
          <div key={category}>
            <h3 style={{ fontSize: '1rem', color: 'var(--text-muted)', marginBottom: '0.75rem' }}>
              {category}
            </h3>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
              {items.map((skill, i) => (
                <span
                  key={i}
                  style={{
                    padding: '0.35rem 0.75rem',
                    background: 'var(--surface2)',
                    borderRadius: 'var(--radius-sm)',
                    fontSize: '0.9rem',
                  }}
                >
                  {skill.name}
                  {skill.level && (
                    <span style={{ color: 'var(--text-muted)', marginLeft: 6 }}>({skill.level})</span>
                  )}
                </span>
              ))}
            </div>
          </div>
        ))}
      </div>
    </section>
  )
}
