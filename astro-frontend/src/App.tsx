import { useState } from 'react'
import './App.css'

type Scene = {
  scene_number: number
  title: string
  description: string
  camera: string
  lighting: string
  transition: string
  duration_seconds: number
}

type Planning = {
  quality?: {
    score: number
    status: string
    issues: string[]
    recommendations: string[]
  }
  scene_plan?: {
    total_duration: number
    scene_count: number
    scenes: Scene[]
  }
  video_generation?: {
    status: string
    message: string
  }
}

function App() {
  const [language, setLanguage] = useState<'ar' | 'en'>('ar')
  const [prompt, setPrompt] = useState('')
  const [style, setStyle] = useState('cinematic')
  const [duration, setDuration] = useState('10')
  const [image, setImage] = useState<File | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [planning, setPlanning] = useState<Planning | null>(null)

  const isArabic = language === 'ar'

  const generate = async () => {
    if (!prompt.trim()) {
      setError(isArabic ? 'يرجى كتابة وصف الفيديو أولاً.' : 'Please describe your video first.')
      return
    }

    setLoading(true)
    setError('')
    setPlanning(null)

    try {
      const formData = new FormData()
      formData.append('prompt', prompt)
      formData.append('style', style)
      formData.append('duration', duration)

      if (image) formData.append('image', image)

      const response = await fetch(
        'https://astro-ai-vjrm.onrender.com/api/video-requests',
        { method: 'POST', body: formData }
      )

      const result = await response.json()

      if (!response.ok) {
        throw new Error(result.error || 'Request failed')
      }

      setPlanning(result.planning || null)
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : (isArabic ? 'تعذر الاتصال بالخادم.' : 'Could not connect to server.')
      )
    } finally {
      setLoading(false)
    }
  }

  return (
    <main className="app">
      <nav className="navbar">
        <h1>ASTRO <span>AI</span></h1>
        <button onClick={() => setLanguage(isArabic ? 'en' : 'ar')}>
          {isArabic ? 'English' : 'العربية'}
        </button>
      </nav>

      <section className="hero">
        <div className="glow">✦</div>
        <p className="tag">NEXT GENERATION AI VIDEO</p>
        <h2>
          {isArabic ? 'حوّل خيالك إلى واقع' : 'Turn Your Imagination Into Reality'}
        </h2>
        <p className="subtitle">
          {isArabic
            ? 'اصنع فيديوهات سينمائية مذهلة باستخدام الذكاء الاصطناعي'
            : 'Create stunning cinematic videos with AI'}
        </p>
      </section>

      <section className="workspace" dir={isArabic ? 'rtl' : 'ltr'}>
        <h2>{isArabic ? 'أنشئ فيديو جديداً' : 'Create New Video'}</h2>

        <label>{isArabic ? 'صف الفيديو الذي تتخيله' : 'Describe your video'}</label>
        <textarea
          value={prompt}
          onChange={e => setPrompt(e.target.value)}
          placeholder={isArabic ? 'اكتب وصف الفيديو بالتفصيل...' : 'Describe your video in detail...'}
        />

        <label>{isArabic ? 'أسلوب الفيديو' : 'Video style'}</label>
        <select value={style} onChange={e => setStyle(e.target.value)}>
          <option value="cinematic">{isArabic ? 'سينمائي' : 'Cinematic'}</option>
          <option value="realistic">{isArabic ? 'واقعي' : 'Realistic'}</option>
          <option value="anime">{isArabic ? 'أنمي' : 'Anime'}</option>
          <option value="fantasy">{isArabic ? 'خيالي' : 'Fantasy'}</option>
          <option value="scifi">{isArabic ? 'خيال علمي' : 'Science Fiction'}</option>
        </select>

        <label>{isArabic ? 'مدة الفيديو' : 'Video duration'}</label>
        <select value={duration} onChange={e => setDuration(e.target.value)}>
          <option value="5">5 {isArabic ? 'ثوانٍ' : 'seconds'}</option>
          <option value="10">10 {isArabic ? 'ثوانٍ' : 'seconds'}</option>
          <option value="15">15 {isArabic ? 'ثوانٍ' : 'seconds'}</option>
        </select>

        <label>{isArabic ? 'صورة مرجعية للشخصية' : 'Character reference image'}</label>
        <input
          type="file"
          accept="image/jpeg,image/png,image/webp"
          onChange={e => setImage(e.target.files?.[0] || null)}
        />
        {image && <p>{image.name}</p>}

        <button className="generate" onClick={generate} disabled={loading}>
          {loading
            ? (isArabic ? 'جارٍ إعداد الخطة...' : 'Preparing plan...')
            : `✨ ${isArabic ? 'إنشاء الفيديو' : 'Generate Video'}`}
        </button>

        {error && (
          <div className="result">
            <h3>{isArabic ? 'حدث خطأ' : 'Something went wrong'}</h3>
            <p>{error}</p>
          </div>
        )}

        {planning && (
          <section className="result">
            <h2>{isArabic ? 'نتائج ASTRO AI' : 'ASTRO AI Results'}</h2>

            {planning.quality && (
              <div>
                <h3>{isArabic ? 'تقييم جودة الوصف' : 'Prompt Quality'}</h3>
                <h2>{planning.quality.score}/100</h2>
                <p>{planning.quality.status}</p>

                {planning.quality.recommendations?.length > 0 && (
                  <>
                    <h3>{isArabic ? 'توصيات التحسين' : 'Recommendations'}</h3>
                    <ul>
                      {planning.quality.recommendations.map((item, index) => (
                        <li key={index}>{item}</li>
                      ))}
                    </ul>
                  </>
                )}
              </div>
            )}

            {planning.scene_plan && (
              <div>
                <h3>{isArabic ? 'خطة المشاهد السينمائية' : 'Cinematic Scene Plan'}</h3>
                <p>
                  {planning.scene_plan.scene_count} {isArabic ? 'مشاهد' : 'scenes'}
                  {' — '}
                  {planning.scene_plan.total_duration} {isArabic ? 'ثوانٍ' : 'seconds'}
                </p>

                {planning.scene_plan.scenes.map(scene => (
                  <article key={scene.scene_number} className="scene">
                    <h3>
                      {isArabic ? 'المشهد' : 'Scene'} {scene.scene_number}: {scene.title}
                    </h3>
                    <p>{scene.description}</p>
                    <p><strong>{isArabic ? 'الكاميرا:' : 'Camera:'}</strong> {scene.camera}</p>
                    <p><strong>{isArabic ? 'الإضاءة:' : 'Lighting:'}</strong> {scene.lighting}</p>
                    <p><strong>{isArabic ? 'الانتقال:' : 'Transition:'}</strong> {scene.transition}</p>
                    <p>{scene.duration_seconds} {isArabic ? 'ثوانٍ' : 'seconds'}</p>
                  </article>
                ))}
              </div>
            )}

            <div>
              <h3>{isArabic ? 'حالة توليد الفيديو' : 'Video Generation Status'}</h3>
              <p>
                {isArabic
                  ? 'تم إعداد خطة الفيديو بنجاح، لكن محرك توليد الفيديو الحقيقي غير مربوط بعد.'
                  : 'The video plan is ready, but a real video generation engine is not connected yet.'}
              </p>
              <strong>{planning.video_generation?.status || 'not_connected'}</strong>
            </div>
          </section>
        )}
      </section>

      <footer>ASTRO AI © 2026 — Your Imagination. Infinite Creation.</footer>
    </main>
  )
}

export default App
