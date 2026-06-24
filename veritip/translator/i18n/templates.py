# Static translation dicts for fallback multi-lingual verdicts

I18N_TEMPLATES = {
    "en": {
        "title": "Veritip Risk Analysis Card",
        "ticker_label": "Ticker",
        "price_label": "Target Price",
        "sender_label": "Sender",
        "score_label": "Manipulation Score",
        "risk_level_label": "Risk Level",
        "verdicts": {
            "low": "This stock tip appears to come from a verified channel or displays typical trading activity. Always do your own research before investing.",
            "moderate": "Caution: The tip shows moderate signs of risk. The sender may not be SEBI-registered, or the stock displays slight trading/filing anomalies. Avoid high-exposure buying.",
            "high": "🚨 CRITICAL WARNING: High manipulation risk detected! The stock exhibits abnormal volume spikes, the promoter shareholding is highly pledged or low, and the tip text matches historical pump-and-dump language patterns. Buying this stock carries a high risk of capital loss."
        },
        "indicators": {
            "unregistered": "Sender is NOT registered with SEBI.",
            "registered": "Sender is a SEBI registered investment advisor.",
            "volume_anomaly": "Abnormal volume spike / price surge detected recently.",
            "filings_risk": "High promoter share pledge or low promoter holding detected.",
            "signature_match": "Tip uses high-pressure/manipulative marketing phrases."
        }
    },
    "hi": {
        "title": "वेरीटिप जोखिम विश्लेषण कार्ड",
        "ticker_label": "स्टॉक कोड (Ticker)",
        "price_label": "लक्ष्य मूल्य (Target Price)",
        "sender_label": "भेजने वाला (Sender)",
        "score_label": "हेरफेर स्कोर (Manipulation Score)",
        "risk_level_label": "जोखिम स्तर (Risk Level)",
        "verdicts": {
            "low": "यह स्टॉक टिप एक सत्यापित चैनल से आती है या सामान्य व्यावसायिक गतिविधि दिखाती है। निवेश करने से पहले हमेशा खुद का शोध करें।",
            "moderate": "सावधानी: यह टिप मध्यम जोखिम के संकेत दिखाती है। भेजने वाला SEBI-पंजीकृत नहीं हो सकता है, या स्टॉक में मामूली ट्रेडिंग/फाइलिंग विसंगतियां हैं।",
            "high": "🚨 गंभीर चेतावनी: उच्च हेरफेर जोखिम का पता चला है! स्टॉक में असामान्य वॉल्यूम स्पाइक्स हैं, प्रमोटर शेयरहोल्डिंग अत्यधिक गिरवी है, और टिप का पाठ ऐतिहासिक पंप-एंड-डंप भाषा पैटर्नों से मेल खाता है। इस स्टॉक को खरीदने में पूंजी हानि का भारी जोखिम है।"
        },
        "indicators": {
            "unregistered": "भेजने वाला SEBI के साथ पंजीकृत नहीं है।",
            "registered": "भेजने वाला SEBI पंजीकृत निवेश सलाहकार है।",
            "volume_anomaly": "हाल ही में असामान्य वॉल्यूम स्पाइक / मूल्य वृद्धि का पता चला है।",
            "filings_risk": "उच्च प्रमोटर शेयर गिरवी या कम प्रमोटर होल्डिंग पाई गई है।",
            "signature_match": "टिप में दबाव डालने वाले/हेरफेर वाले विपणन वाक्यांशों का उपयोग किया गया है।"
        }
    },
    "ta": {
        "title": "வெரிடிப் அபாய பகுப்பாய்வு அட்டை",
        "ticker_label": "பங்கு குறியீடு (Ticker)",
        "price_label": "இலக்கு விலை (Target Price)",
        "sender_label": "அனுப்பியவர் (Sender)",
        "score_label": "ஏமாற்று மதிப்பெண் (Manipulation Score)",
        "risk_level_label": "அபாய நிலை (Risk Level)",
        "verdicts": {
            "low": "இந்த பங்கு ஆலோசனை ஒரு சரிபார்க்கப்பட்ட சேனலில் இருந்து வருகிறது அல்லது சாதாரண வர்த்தக செயல்பாட்டைக் காட்டுகிறது. முதலீடு செய்வதற்கு முன் எப்போதும் உங்கள் சொந்த ஆராய்ச்சியை செய்யுங்கள்.",
            "moderate": "எச்சரிக்கை: இந்த ஆலோசனை மிதமான அபாய அறிகுறிகளைக் காட்டுகிறது. அனுப்பியவர் SEBI-பதிவு பெற்றவராக இருக்காது, அல்லது பங்குகளில் சிறிய வர்த்தக/தாக்கல் முரண்பாடுகள் உள்ளன.",
            "high": "🚨 கடுமையான எச்சரிக்கை: அதிக ஏமாற்று அபாயம் கண்டறியப்பட்டுள்ளது! பங்குகளில் அசாதாரண வர்த்தக அளவு ஸ்பைக்குகள் உள்ளன, விளம்பரதாரர் பங்குகள் அதிகமாக அடமானம் வைக்கப்பட்டுள்ளன, மேலும் இந்த ஆலோசனை உரை வரலாற்று பம்ப்-அண்ட்-டம்ப் மொழி வடிவங்களுடன் ஒத்துப்போகிறது. இந்த பங்கை வாங்குவது மூலதன இழப்பிற்கு வழிவகுக்கும்."
        },
        "indicators": {
            "unregistered": "அனுப்பியவர் SEBI-ல் பதிவு செய்யப்படவில்லை.",
            "registered": "அனுப்பியவர் SEBI பதிவு செய்யப்பட்ட முதலீட்டு ஆலோசகர் ஆவார்.",
            "volume_anomaly": "அசாதாரண வர்த்தக அளவு ஸ்பைக் / சமீபத்திய விலை உயர்வு கண்டறியப்பட்டுள்ளது.",
            "filings_risk": "விளம்பரதாரர் பங்குகளின் அதிக அடமானம் அல்லது குறைந்த விளம்பரதாரர் பங்கு இருப்பு கண்டறியப்பட்டுள்ளது.",
            "signature_match": "இந்த ஆலோசனை உரை அதிக அழுத்தம் கொடுக்கும்/ஏமாற்றும் சந்தைப்படுத்தல் சொற்களைப் பயன்படுத்துகிறது."
        }
    },
    "te": {
        "title": "వెరిటిప్ రిస్క్ విశ్లేషణ కార్డ్",
        "ticker_label": "స్టాక్ కోడ్ (Ticker)",
        "price_label": "లక్ష్య ధర (Target Price)",
        "sender_label": "పంపినవారు (Sender)",
        "score_label": "రిస్క్ స్కోరు (Manipulation Score)",
        "risk_level_label": "ప్రమాద స్థాయి (Risk Level)",
        "verdicts": {
            "low": "ఈ స్టాక్ సలహా ధృవీకరించబడిన ఛానెల్ నుండి వచ్చినట్లు కనిపిస్తోంది లేదా సాధారణ ట్రేడింగ్ కార్యాచరణను చూపుతుంది. పెట్టుబడి పెట్టడానికి ముందు ఎల్లప్పుడూ మీ స్వంత పరిశోధన చేసుకోండి.",
            "moderate": "జాగ్రత్త: ఈ సలహా మధ్యస్థ ప్రమాద సంకేతాలను చూపుతుంది. పంపినవారు SEBI-నమోదు పొంది ఉండకపోవచ్చు లేదా స్టాక్ ట్రేడింగ్/ఫైలింగ్లలో స్వల్ప తేడాలు ఉన్నాయి.",
            "high": "🚨 తీవ్రమైన హెచ్చరిక: అత్యధిక మోసపూరిత రిస్క్ కనుగొనబడింది! స్టాక్ లో అసాధారణ వాల్యూమ్ పెరిగింది, ప్రమోటర్ షేర్ హోల్డింగ్ ఎక్కువగా తాకట్టు పెట్టబడింది, మరియు సలహా టెక్స్ట్ గత పంప్-అండ్-డంప్ నమూనాలతో సరిపోలుతోంది. ఈ స్టాక్ కొనడం వల్ల మీ పెట్టుబడి నష్టపోయే ప్రమాదం ఉంది."
        },
        "indicators": {
            "unregistered": "పంపినవారు SEBI వద్ద నమోదు కాలేదు.",
            "registered": "పంపినవారు SEBI నమోదిత పెట్టుబడి సలహాదారు.",
            "volume_anomaly": "ఇటీవల అసాధారణ వాల్యూమ్ స్పైక్ / ధర పెరుగుదల కనుగొనబడింది.",
            "filings_risk": "ప్రమోటర్ షేర్లలో అధిక తాకట్టు లేదా తక్కువ ప్రమోటర్ హోల్డింగ్ కనుగొనబడింది.",
            "signature_match": "ఈ సలహాలో అత్యంత ఒత్తిడితో కూడిన/రిస్క్ కలిగించే మార్కెటింగ్ పదాలు ఉపయోగించబడ్డాయి."
        }
    }
}
