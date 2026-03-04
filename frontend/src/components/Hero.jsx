export default function Hero({ profile }) {
  return (
    <section id="hero" style={{ paddingTop: '5rem', paddingBottom: '5rem', textAlign: 'center' }}>
      <h1 style={{ marginBottom: '0.5rem' }}>{profile?.name || 'Votre Nom'}</h1>
      <p style={{ fontSize: '1.25rem', color: 'var(--accent)', marginBottom: '1rem' }}>
        {profile?.title || 'Développeur'}
      </p>
      <p style={{ color: 'var(--text-muted)', maxWidth: 560, margin: '0 auto' }}>
        {profile?.bio || 'Bienvenue sur mon portfolio. Utilisez le chatbot en bas à droite pour vous guider.'}
      </p>
    </section>
  )
}
