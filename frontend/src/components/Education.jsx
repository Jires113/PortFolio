export default function Education({ education }) {
  if (!education?.length) return null

  return (
    <section id="education">
      <h2>Formation</h2>
      <ul style={{ listStyle: 'none', display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
        {education.map((edu, i) => (
          <li
            key={i}
            style={{
              padding: '1rem',
              background: 'var(--surface)',
              borderRadius: 'var(--radius-sm)',
            }}
          >
            <strong>{edu.degree}</strong> — {edu.school}
            {edu.year && <span style={{ color: 'var(--text-muted)' }}> ({edu.year})</span>}
          </li>
        ))}
      </ul>
    </section>
  )
}
