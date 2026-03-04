export default function Contact({ profile }) {
  const email = profile?.email
  const linkedin = profile?.linkedin
  const github = profile?.github

  if (!email && !linkedin && !github) return null

  return (
    <section id="contact">
      <h2>Contact</h2>
      <div style={{ display: 'flex', flexWrap: 'wrap', gap: '1rem' }}>
        {email && (
          <a
            href={`mailto:${email}`}
            style={{
              display: 'inline-flex',
              alignItems: 'center',
              gap: '0.5rem',
              padding: '0.75rem 1.25rem',
              background: 'var(--accent)',
              color: 'white',
              borderRadius: 'var(--radius-sm)',
              fontWeight: 600,
            }}
          >
            Email
          </a>
        )}
        {linkedin && (
          <a
            href={linkedin}
            target="_blank"
            rel="noopener noreferrer"
            style={{
              display: 'inline-flex',
              alignItems: 'center',
              gap: '0.5rem',
              padding: '0.75rem 1.25rem',
              background: 'var(--surface2)',
              color: 'var(--text)',
              borderRadius: 'var(--radius-sm)',
              border: '1px solid var(--border)',
            }}
          >
            LinkedIn
          </a>
        )}
        {github && (
          <a
            href={github}
            target="_blank"
            rel="noopener noreferrer"
            style={{
              display: 'inline-flex',
              alignItems: 'center',
              gap: '0.5rem',
              padding: '0.75rem 1.25rem',
              background: 'var(--surface2)',
              color: 'var(--text)',
              borderRadius: 'var(--radius-sm)',
              border: '1px solid var(--border)',
            }}
          >
            GitHub
          </a>
        )}
      </div>
    </section>
  )
}
