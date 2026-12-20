from dataclasses import dataclass
import re
import unicodedata
from core.lexicon import astro_lexicon


@dataclass
class QualityReport:
    score: int
    status: str
    issues: list[str]
    recommendations: list[str]
    analysis: dict


class AstroQualityDirector:

    CATEGORIES = {
        "subject": {
            "weight": 20,
            "keywords": """
            hero person character man woman boy girl child human
            dinosaur dragon animal creature robot monster warrior
            bird dog cat horse wolf lion tiger elephant fish
            alien astronaut superhero princess king queen soldier
            car bicycle motorcycle airplane spaceship train
            building castle house tree flower
            شخصية رجل امرأة بطل طفل فتاة ولد انسان ديناصور تنين
            حيوان مخلوق روبوت وحش محارب طائر كلب قط حصان ذئب
            اسد نمر فيل سمكة فضائي رائد فضاء بطل خارق اميرة
            ملك ملكة جندي سيارة دراجة دراجة نارية طائرة سفينة
            فضائية قطار مبنى قلعة منزل شجرة زهرة
            personnage homme femme enfant héros dinosaure dragon
            animal créature robot monstre guerrier oiseau chien
            chat cheval voiture vélo avion vaisseau château maison
            """
        },
        "action": {
            "weight": 20,
            "keywords": """
            run running walk walking fly flying fight fighting
            dance dancing jump jumping swim swimming drive riding
            ride move moving running falling exploding transforming
            chasing chasing climbing exploring fighting smiling
            speaking talking laughing crying shooting building
            running through flying over traveling escaping
            يجري يركض يمشي يطير يحلق يقاتل يرقص يقفز يسبح يقود
            يركب يتحرك يسقط ينفجر يتحول يطارد يتسلق يستكشف
            يبتسم يتكلم يضحك يبكي يبني يهرب يسافر يركض عبر
            يطير فوق
            courir court courent courant marcher marche marchent marchant voler vole volent volant combattre combat combatte danser danse dansent sauter saute sautent nager nage nagent
            conduire rouler bouger tomber exploser transformer
            poursuivre grimper explorer sourire parler rire pleurer
            construire fuir voyager
            """
        },
        "environment": {
            "weight": 15,
            "keywords": """
            city forest room street mountain ocean beach desert
            village futuristic city space planet galaxy sky clouds
            underwater jungle island battlefield castle village
            night daytime sunrise sunset countryside building
            مدينة غابة غرفة شارع جبل بحر شاطئ صحراء قرية
            مدينة مستقبلية فضاء كوكب مجرة سماء سحب تحت الماء
            غابة استوائية جزيرة ساحة معركة ليل نهار شروق غروب
            ريف مبنى
            ville forêt chambre rue montagne océan plage désert
            village espace planète ciel nuages sous-marin jungle
            île nuit jour lever coucher soleil campagne bâtiment
            """
        },
        "camera": {
            "weight": 20,
            "keywords": """
            camera shot closeup close-up wide shot aerial shot
            tracking shot drone view pov perspective angle
            cinematic camera pan zoom dolly tilt orbit handheld
            slow motion focus depth of field establishing shot
            كاميرا لقطة تصوير زاوية زوايا منظور تقريب واسعة
            جوية تتبع بانوراما حركة الكاميرا زوم دوران
            حركة بطيئة تركيز عمق المجال لقطة تأسيسية
            caméra plan gros plan plan large vue aérienne
            travelling panoramique zoom angle perspective ralenti
            mise au point profondeur de champ
            """
        },
        "lighting": {
            "weight": 15,
            "keywords": """
            light lighting shadow shadows sunlight moonlight
            golden hour sunset sunrise neon glow bright dark
            dramatic lighting soft light backlight reflections
            atmosphere fog smoke glowing rays
            إضاءة ظل ظلال ضوء الشمس ضوء القمر شروق غروب
            نيون توهج ساطع مظلم إضاءة درامية ناعم خلفية
            انعكاسات ضباب دخان أشعة
            lumière éclairage ombre soleil lune coucher lever
            néon brillant sombre dramatique doux reflets brouillard
            fumée rayons
            """
        },
        "style": {
            "weight": 10,
            "keywords": """
            cinematic realistic realism photorealistic anime
            animation fantasy sci-fi science fiction 3d
            illustration cartoon horror action adventure epic
            documentary vintage cyberpunk futuristic surreal
            سينمائي واقعي واقعية انمي أنمي رسوم متحركة خيالي
            خيال علمي ثلاثي الأبعاد كرتوني رعب مغامرة ملحمي
            وثائقي قديم سايبربانك مستقبلي سريالي
            cinématique réaliste anime animation fantastique
            science-fiction 3d illustration dessin animé horreur
            aventure épique documentaire futuriste surréaliste
            """
        }
    }

    RECOMMENDATIONS = {
        "subject": "Describe the main subject clearly.",
        "action": "Describe what the subject does.",
        "environment": "Add details about the environment and background.",
        "camera": "Add camera angles and movement.",
        "lighting": "Describe lighting, shadows and atmosphere.",
        "style": "Choose a clear visual style."
    }

    @staticmethod
    def normalize(text: str) -> str:
        text = unicodedata.normalize("NFKC", text.lower())
        text = "".join(
            char for char in text
            if unicodedata.category(char) != "Mn"
        )
        text = re.sub(r"[أإآٱ]", "ا", text)
        text = text.replace("ى", "ي").replace("ة", "ه")
        text = re.sub(r"[^\w\s-]", " ", text)
        return re.sub(r"\s+", " ", text).strip()

    def evaluate(self, prompt: str) -> QualityReport:
        if not prompt or not prompt.strip():
            raise ValueError("Video description is required")

        text = prompt.strip()
        normalized = self.normalize(text)
        words = set(normalized.split())

        analysis = {}
        recommendations = []
        issues = []
        score = 0

        # Understand the prompt using ASTRO's internal knowledge base.
        knowledge = astro_lexicon.understand(text)
        understood_categories = set(knowledge["categories"])

        for category, settings in self.CATEGORIES.items():
            keywords = self.normalize(settings["keywords"]).split()

            keyword_found = any(
                keyword in words
                or (len(keyword) >= 4 and keyword in normalized)
                for keyword in keywords
            )

            knowledge_found = category in understood_categories
            found = keyword_found or knowledge_found

            analysis[category] = found

            if found:
                score += settings["weight"]
            else:
                recommendations.append(
                    self.RECOMMENDATIONS[category]
                )

        if len(text) < 30:
            issues.append("Description lacks sufficient detail.")
        elif len(text) >= 150:
            score = min(100, score + 5)

        if len(text) > 4000:
            issues.append("Description is too long.")
            score = max(0, score - 5)

        score = max(0, min(100, score))

        if score >= 80:
            status = "excellent"
        elif score >= 60:
            status = "good"
        elif score >= 40:
            status = "needs_improvement"
        else:
            status = "weak"

        return QualityReport(
            score=score,
            status=status,
            issues=issues,
            recommendations=recommendations,
            analysis=analysis
        )


quality_director = AstroQualityDirector()
