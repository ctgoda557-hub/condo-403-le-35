#!/usr/bin/env python3
"""Génère le site statique Le 35 (5 langues + QR code).

Usage : python3 build.py   (puis servir le dossier, voir README.md)
"""
import html
import os

import qrcode

ROOT = os.path.dirname(os.path.abspath(__file__))
# Adresse LAN du Mac (IP fixe recommandée dans le routeur). Le QR encode cette URL.
SITE_URL = "https://ctgoda557-hub.github.io/condo-403-le-35/"

LANGS = [
    ("en", "English"),
    ("zh", "中文"),
    ("hi", "हिन्दी"),
    ("es", "Español"),
    ("fr", "Français"),
]
NAMES = dict(LANGS)

UI = {
    "en": dict(home="Home", choose="Choose your language", hours="Opening hours",
               download="Download PDF", thanks="Thank you", qr="Scan to open this guide",
               back="Back to home", managed="Managed by Riviera Management",
               important="Important", welcome="Welcome"),
    "zh": dict(home="首页", choose="请选择语言", hours="开放时间",
               download="下载 PDF", thanks="谢谢", qr="扫码打开本指南",
               back="返回首页", managed="由 Riviera Management 管理",
               important="重要提示", welcome="欢迎"),
    "hi": dict(home="होम", choose="अपनी भाषा चुनें", hours="उपयोग का समय",
               download="PDF डाउनलोड करें", thanks="धन्यवाद", qr="इस गाइड को खोलने के लिए स्कैन करें",
               back="होम पर वापस", managed="Riviera Management द्वारा प्रबंधित",
               important="महत्वपूर्ण", welcome="स्वागत है"),
    "es": dict(home="Inicio", choose="Elige tu idioma", hours="Horario",
               download="Descargar PDF", thanks="Gracias", qr="Escanea para abrir esta guía",
               back="Volver al inicio", managed="Administrado por Riviera Management",
               important="Importante", welcome="Bienvenido"),
    "fr": dict(home="Accueil", choose="Choisissez votre langue", hours="Heures d'ouverture",
               download="Télécharger le PDF", thanks="Merci", qr="Scannez pour ouvrir ce guide",
               back="Retour à l'accueil", managed="Géré par Riviera Management",
               important="Important", welcome="Bienvenue"),
}

TOPIC_ORDER = ["smoking", "pool", "washer", "gym", "parking", "access"]

# Contenu par langue et par règlement.
# Clés : name, hours (opt), intro (opt), items (liste), steps (washer), important (opt),
#        poster (image dans assets/posters) ou pdf (dans assets/pdf)
C = {
    "en": {
        "smoking": dict(name="No smoking area", poster="smoking.jpg",
            intro="Smoking is not allowed in this area, including cigarettes, vapes or similar devices."),
        "pool": dict(name="Pool rules", hours="8 a.m. – 11 p.m.", poster="pool.jpg", items=[
            "Please shower and rinse off before entering the pool.",
            "No lifeguard on duty. Swim at your own risk.",
            "Children 12 and under must always be accompanied and supervised by an adult.",
            "No glass containers around the pool.",
            "No food in the pool area. Only on the terrace.",
            "Drinks only in unbreakable containers (plastic or metal).",
            "No diving (shallow water).",
            "No running around the pool.",
            "Be respectful of other residents. Keep noise to a reasonable level.",
            "Keep the pool area clean. Dispose of your trash in the bins.",
            "Do not enter the pool if you are sick (e.g., fever, contagious illness).",
            "No smoking at any time on the terrace or in the pool area.",
            "No animals allowed on the terrace, in the pool area, or anywhere on this floor."]),
        "washer": dict(name="Washer guide", intro="LG · model CWG27MSCRS", poster="washer.jpg",
            steps=[
                ("Prepare your laundry", ["Separate whites, colors and delicates.", "Check pockets.",
                    "Load clothes without overfilling the drum (maximum capacity: 10.3 kg)."]),
                ("Select the cycle", ["HOT: Hot water. For sturdy fabrics and towels.",
                    "WARM: Warm water. For everyday laundry.", "COLD: Cold water. For colored clothes and regular laundry.",
                    "DELICATES: Gentle cycle. For delicate and sensitive fabrics.",
                    "HYGIENE: Only if this option is displayed on the machine."]),
                ("Start the wash", ["Choose the desired cycle.", "Follow the instructions on the machine display.",
                    "Press START to begin."]),
                ("When finished", ["Wait for the cycle to finish.", "Remove your laundry.",
                    "Leave the door slightly open to ventilate the drum.", "Keep the area clean and tidy."]),
            ],
            important=["Do not overload the washer.", "Use only suitable laundry products.",
                "Do not wash items contaminated with gasoline, oils or flammable substances.",
                "Do not leave objects in pockets.", "This model has an automatic detergent dispensing system."]),
        "gym": dict(name="Gym rules", hours="6:00 a.m. – 11:00 p.m.", pdf="gym.pdf", items=[
            "Close the doors before leaving.", "Turn off the lights before leaving.",
            "Turn off the air conditioning before leaving.",
            "Put the equipment back always in the same place.",
            "Disinfect your equipment after use — thank you."]),
        "parking": dict(name="Parking", intro="Exclusive use: owners and tenants / residents.", pdf="parking.pdf", items=[
            "Not permitted for suppliers, contractors or external service staff.",
            "Please use only the parking spaces assigned to each authorized user, to keep order, availability and the proper functioning of the common areas."]),
        "access": dict(name="Restricted access", intro="Owners and tenants only.", pdf="access.pdf", items=[
            "Suppliers and contractors not permitted."]),
    },
    "zh": {
        "smoking": dict(name="禁烟区", poster="smoking.jpg",
            intro="本区域禁止吸烟，包括香烟、电子烟或类似设备。"),
        "pool": dict(name="泳池规则", hours="8:00 – 23:00", poster="pool.jpg", items=[
            "入池前请先淋浴冲洗。",
            "无救生员值班，请自行注意安全。",
            "12岁及以下儿童必须始终由成人陪同并看护。",
            "泳池周围禁止使用玻璃容器。",
            "泳池区域禁止饮食，仅可在露台食用。",
            "仅允许使用不易碎容器（塑料或金属）盛放饮品。",
            "禁止跳水（水浅）。",
            "禁止在泳池周围奔跑。",
            "请尊重其他住户，保持合理的音量。",
            "请保持泳池区域整洁，将垃圾放入垃圾桶。",
            "如您身体不适（如发烧、传染性疾病），请勿入池。",
            "露台和泳池区域任何时候都禁止吸烟。",
            "露台、泳池区域及本楼层禁止携带动物。"]),
        "washer": dict(name="洗衣机指南", intro="LG · 型号 CWG27MSCRS", poster="washer.jpg",
            steps=[
                ("准备衣物", ["分开白色衣物、彩色衣物和精致衣物。", "检查口袋。",
                    "装衣时不要超过滚筒容量（最大 10.3 kg）。"]),
                ("选择程序", ["HOT：热水。适用于厚实织物和毛巾。", "WARM：温水。适用于日常衣物。",
                    "COLD：冷水。适用于彩色衣物和普通洗涤。", "DELICATES：精洗程序。适用于精细、敏感面料。",
                    "HYGIENE：仅在机器显示此选项时使用。"]),
                ("开始洗涤", ["选择所需程序。", "按照机器显示屏的提示操作。", "按 START 开始。"]),
                ("洗完之后", ["等待程序结束。", "取出衣物。", "将门微微打开以通风。", "保持周围干净整洁。"]),
            ],
            important=["请勿超载洗衣机。", "仅使用适合的洗涤用品。",
                "请勿清洗沾有汽油、油类或易燃物质的衣物。", "请勿将物品留在口袋中。",
                "本机型配有自动投放洗涤剂系统。"]),
        "gym": dict(name="健身房规则", hours="6:00 – 23:00", pdf="gym.pdf", items=[
            "离开前请关门。", "离开前请关灯。", "离开前请关闭空调。",
            "器械使用后请始终放回原位。", "使用后请消毒器械 — 谢谢。"]),
        "parking": dict(name="停车场", intro="专用：业主、租户 / 住户。", pdf="parking.pdf", items=[
            "禁止供应商、承包商及外部服务人员使用。",
            "请仅使用分配给您的车位，以维持秩序、车位可用性及公共区域的正常运作。"]),
        "access": dict(name="限制进入", intro="仅限业主和租户。", pdf="access.pdf", items=[
            "不允许供应商和承包商进入。"]),
    },
    "hi": {
        "smoking": dict(name="धूम्रपान निषेध क्षेत्र", poster="smoking.jpg",
            intro="इस क्षेत्र में धूम्रपान की अनुमति नहीं है, जिसमें सिगरेट, वेप या इसी तरह के उपकरण भी शामिल हैं।"),
        "pool": dict(name="पूल के नियम", hours="सुबह 8 – रात 11 बजे", poster="pool.jpg", items=[
            "पूल में जाने से पहले नहाकर शरीर धो लें।",
            "यहाँ कोई लाइफगार्ड नहीं है। अपने जोखिम पर तैरें।",
            "12 वर्ष और उससे कम उम्र के बच्चों के साथ हमेशा कोई वयस्क होना चाहिए।",
            "पूल के आसपास काँच के बर्तन न ले जाएँ।",
            "पूल क्षेत्र में खाना वर्जित है। केवल टेरेस पर खा सकते हैं।",
            "केवल अटूट बर्तनों (प्लास्टिक या धातु) में पेय ले जाएँ।",
            "कूदना मना है (पानी उथला है)।",
            "पूल के आसपास दौड़ना मना है।",
            "अन्य निवासियों का सम्मान करें। शोर उचित स्तर पर रखें।",
            "पूल क्षेत्र साफ़ रखें। कचरा डिब्बों में डालें।",
            "बीमार होने पर (जैसे बुखार, संक्रामक रोग) पूल में न जाएँ।",
            "टेरेस और पूल क्षेत्र में कभी भी धूम्रपान न करें।",
            "टेरेस, पूल क्षेत्र और इस मंज़िल पर कोई भी जानवर अनुमत नहीं है।"]),
        "washer": dict(name="वॉशर गाइड", intro="LG · मॉडल CWG27MSCRS", poster="washer.jpg",
            steps=[
                ("कपड़े तैयार करें", ["सफ़ेद, रंगीन और नाज़ुक कपड़े अलग करें।", "जेबें जाँच लें।",
                    "ड्रम को ज़्यादा न भरें (अधिकतम क्षमता: 10.3 kg)।"]),
                ("प्रोग्राम चुनें", ["HOT: गर्म पानी, मज़बूत कपड़ों और तौलियों के लिए।",
                    "WARM: गुनगुना पानी, रोज़ के कपड़ों के लिए।", "COLD: ठंडा पानी, रंगीन और सामान्य कपड़ों के लिए।",
                    "DELICATES: नाज़ुक कपड़ों के लिए हल्का चक्र।",
                    "HYGIENE: केवल तभी जब मशीन पर यह विकल्प दिखे।"]),
                ("धुलाई शुरू करें", ["इच्छित प्रोग्राम चुनें।", "मशीन स्क्रीन के निर्देश मानें।",
                    "शुरू करने के लिए START दबाएँ।"]),
                ("पूरा होने पर", ["प्रोग्राम पूरा होने तक प्रतीक्षा करें।", "कपड़े निकालें।",
                    "ड्रम हवादार रखने के लिए दरवाज़ा थोड़ा खुला छोड़ें।", "जगह साफ़ और व्यवस्थित रखें।"]),
            ],
            important=["मशीन को ज़्यादा न भरें।", "केवल उपयुक्त डिटर्जेंट का उपयोग करें।",
                "पेट्रोल, तेल या ज्वलनशील पदार्थों से दूषित कपड़े न धोएँ।", "जेबों में सामान न छोड़ें।",
                "इस मॉडल में स्वचालित डिटर्जेंट डिस्पेंसिंग सिस्टम है।"]),
        "gym": dict(name="जिम के नियम", hours="सुबह 6:00 – रात 11:00", pdf="gym.pdf", items=[
            "छोड़ने से पहले दरवाज़े बंद करें।", "छोड़ने से पहले लाइटें बंद करें।",
            "छोड़ने से पहले एयर कंडीशनर बंद करें।",
            "उपकरण हमेशा उसी जगह वापस रखें।",
            "उपयोग के बाद उपकरण साफ़ करें — धन्यवाद।"]),
        "parking": dict(name="पार्किंग", intro="केवल निवासियों के लिए: मालिक, किरायेदार / निवासी।", pdf="parking.pdf", items=[
            "आपूर्तिकर्ता, ठेकेदार और बाहरी सेवा कर्मी अनुमत नहीं हैं।",
            "कृपया केवल अपने लिए निर्धारित पार्किंग स्थान का उपयोग करें, ताकि व्यवस्था और साझा क्षेत्रों का सही संचालन बना रहे।"]),
        "access": dict(name="सीमित प्रवेश", intro="केवल मालिकों और किरायेदारों के लिए।", pdf="access.pdf", items=[
            "आपूर्तिकर्ता और ठेकेदार अनुमत नहीं हैं।"]),
    },
    "es": {
        "smoking": dict(name="Zona libre de humo", poster="smoking.jpg",
            intro="No está permitido fumar en esta área, incluidos cigarrillos, vapeadores o dispositivos similares."),
        "pool": dict(name="Reglas de la piscina", hours="8 h – 23 h", poster="pool.jpg", items=[
            "Dúchese y enjuáguese antes de entrar a la piscina.",
            "No hay salvavidas en servicio. Nade bajo su propio riesgo.",
            "Los niños de 12 años o menos deben estar siempre acompañados y supervisados por un adulto.",
            "No se permiten envases de vidrio alrededor de la piscina.",
            "No se permite comida en el área de la piscina. Solo en la terraza.",
            "Solo se permiten bebidas en envases irrompibles (plástico o metal).",
            "Prohibido clavarse (agua poco profunda).",
            "No correr alrededor de la piscina.",
            "Mantenga un nivel de ruido razonable y respete a los demás residentes.",
            "Mantenga el área de la piscina limpia. Deposite su basura en los contenedores.",
            "No entre a la piscina si está enfermo (p. ej., fiebre, enfermedad contagiosa).",
            "Prohibido fumar en todo momento en la terraza y en el área de la piscina.",
            "No se permiten animales en la terraza, en el área de la piscina ni en todo este piso."]),
        "washer": dict(name="Lavadora", intro="LG · modelo CWG27MSCRS", poster="washer.jpg",
            steps=[
                ("Prepara la ropa", ["Separa la ropa blanca, de color y delicada.", "Revisa los bolsillos.",
                    "Introduce la ropa sin sobrecargar el tambor (capacidad máxima: 10.3 kg)."]),
                ("Selecciona el ciclo", ["HOT: Agua caliente. Para prendas resistentes y toallas.",
                    "WARM: Agua tibia. Para ropa de uso diario.", "COLD: Agua fría. Para ropa de color y lavado habitual.",
                    "DELICATES: Ciclo delicado. Para prendas finas y sensibles.",
                    "HYGIENE: Solo si esta opción aparece en la pantalla del equipo."]),
                ("Inicia el lavado", ["Selecciona el ciclo deseado.", "Sigue las indicaciones en la pantalla del equipo.",
                    "Presiona START para comenzar."]),
                ("Al finalizar", ["Espera a que termine el ciclo.", "Retira toda tu ropa.",
                    "Deja la puerta ligeramente abierta para ventilar el tambor.", "Mantén el área limpia y ordenada."]),
            ],
            important=["No sobrecargues la lavadora.", "Utiliza únicamente productos de lavado adecuados.",
                "No laves prendas contaminadas con gasolina, aceites o sustancias inflamables.",
                "No dejes objetos en los bolsillos.",
                "Este modelo cuenta con un sistema automático de dosificación de detergente."]),
        "gym": dict(name="Reglas del gimnasio", hours="6:00 a. m. – 11:00 p. m.", pdf="gym.pdf", items=[
            "Cerrar las puertas antes de salir.", "Apagar las luces antes de salir.",
            "Apagar el aire acondicionado antes de salir.",
            "Volver a colocar el equipo siempre en el mismo lugar.",
            "Desinfecte sus aparatos después de usarlos — gracias."]),
        "parking": dict(name="Estacionamiento", intro="Uso exclusivo: propietarios, inquilinos / residentes.", pdf="parking.pdf", items=[
            "No permitido para proveedores, contratistas ni personal de servicios externos.",
            "Utilice únicamente los espacios de estacionamiento correspondientes a cada usuario autorizado, para mantener el orden y el correcto funcionamiento de las áreas comunes."]),
        "access": dict(name="Uso exclusivo", intro="Uso exclusivo para propietarios e inquilinos.", pdf="access.pdf", items=[
            "Proveedores y contratistas no autorizados."]),
    },
    "fr": {
        "smoking": dict(name="Zone non-fumeur", poster="smoking.jpg",
            intro="Il est interdit de fumer dans cette zone, y compris les cigarettes, les cigarettes électroniques (vape) ou tout dispositif similaire."),
        "pool": dict(name="Règles de la piscine", hours="8 h – 23 h", poster="pool.jpg", items=[
            "Veuillez prendre une douche et vous rincer avant d'entrer dans la piscine.",
            "Aucun sauveteur en service. Nagez à vos propres risques.",
            "Les enfants de 12 ans et moins doivent toujours être accompagnés et surveillés par un adulte.",
            "Aucun contenant de verre autour de la piscine.",
            "Aucune nourriture dans la zone de la piscine. Seulement sur la terrasse.",
            "Boissons uniquement dans des contenants incassables (plastique ou métal).",
            "Plongeon interdit (eau peu profonde).",
            "Ne pas courir autour de la piscine.",
            "Soyez respectueux des autres résidents. Gardez un niveau de bruit raisonnable.",
            "Gardez la zone de la piscine propre. Jetez vos déchets dans les poubelles.",
            "Ne pas entrer dans la piscine si vous êtes malade (p. ex. : fièvre, maladie contagieuse).",
            "Terrasse et zone de la piscine non-fumeurs en tout temps.",
            "Animaux interdits sur la terrasse, dans le secteur piscine et sur tout l'étage."]),
        "washer": dict(name="Lave-linge", intro="LG · modèle CWG27MSCRS", poster="washer.jpg",
            steps=[
                ("Préparez votre linge", ["Séparez le linge blanc, les couleurs et les textiles délicats.",
                    "Vérifiez les poches.", "Chargez le linge sans surcharger le tambour (capacité maximale : 10,3 kg)."]),
                ("Sélectionnez le programme", ["HOT : Eau chaude. Pour les textiles résistants et les serviettes.",
                    "WARM : Eau tiède. Pour le linge de tous les jours.",
                    "COLD : Eau froide. Pour les vêtements de couleur et le lavage habituel.",
                    "DELICATES : Programme délicat. Pour les tissus fins et sensibles.",
                    "HYGIENE : Uniquement si cette option est affichée sur l'appareil."]),
                ("Démarrez le lavage", ["Sélectionnez le programme souhaité.", "Suivez les indications sur l'écran de l'appareil.",
                    "Appuyez sur START pour commencer."]),
                ("À la fin du cycle", ["Attendez la fin du programme.", "Retirez votre linge.",
                    "Laissez la porte légèrement ouverte pour aérer le tambour.", "Gardez l'espace propre et bien rangé."]),
            ],
            important=["Ne surchargez pas le lave-linge.", "Utilisez uniquement des produits de lavage adaptés.",
                "Ne lavez pas de vêtements contaminés par de l'essence, des huiles ou des substances inflammables.",
                "Ne laissez pas d'objets dans les poches.",
                "Ce modèle est équipé d'un système automatique de dosage du détergent."]),
        "gym": dict(name="Règles de la salle de sport", hours="6 h – 23 h", pdf="gym.pdf", items=[
            "Refermer les portes avant de quitter.", "Éteindre les lumières avant de quitter.",
            "Éteindre la climatisation avant de quitter.",
            "Replacer les équipements toujours à la même place.",
            "Désinfecter vos appareils après utilisation — merci."]),
        "parking": dict(name="Stationnement", intro="Usage exclusif : propriétaires, locataires / résidents.", pdf="parking.pdf", items=[
            "Interdit aux fournisseurs, entrepreneurs et personnel de services externes.",
            "Merci de n'utiliser que les places de stationnement correspondant à chaque utilisateur autorisé, afin de maintenir l'ordre et le bon fonctionnement des aires communes."]),
        "access": dict(name="Accès réservé", intro="Réservé aux propriétaires et locataires.", pdf="access.pdf", items=[
            "Fournisseurs et entrepreneurs non autorisés."]),
    },
}


ALLOWED_LABEL = {"en": "Allowed for", "zh": "允许", "hi": "अनुमत", "es": "Exclusivo para", "fr": "Réservé aux"}
FORBIDDEN_LABEL = {"en": "Not permitted for", "zh": "禁止", "hi": "अनुमति नहीं", "es": "No permitido para", "fr": "Interdit aux"}

# Listes « réservé à / interdit à » tirées des PDF (parking et accès), dans chaque langue.
LISTS = {
    "en": {"parking": (["Owners", "Tenants / residents"], ["Suppliers", "Contractors", "External service staff"]),
           "access": (["Owners", "Tenants"], ["Suppliers", "Contractors"])},
    "zh": {"parking": (["业主", "租户 / 住户"], ["供应商", "承包商", "外部服务人员"]),
           "access": (["业主", "租户"], ["供应商", "承包商"])},
    "hi": {"parking": (["मालिक", "किरायेदार / निवासी"], ["आपूर्तिकर्ता", "ठेकेदार", "बाहरी सेवा कर्मी"]),
           "access": (["मालिक", "किरायेदार"], ["आपूर्तिकर्ता", "ठेकेदार"])},
    "es": {"parking": (["Propietarios", "Inquilinos / residentes"], ["Proveedores", "Contratistas", "Personal de servicios externos"]),
           "access": (["Propietarios", "Inquilinos"], ["Proveedores", "Contratistas"])},
    "fr": {"parking": (["Propriétaires", "Locataires / résidents"], ["Fournisseurs", "Entrepreneurs", "Personnel de services externes"]),
           "access": (["Propriétaires", "Locataires"], ["Fournisseurs", "Entrepreneurs"])},
}
for _code, _topics in LISTS.items():
    for _t, (_ok, _no) in _topics.items():
        C[_code][_t]["allowed"] = _ok
        C[_code][_t]["forbidden"] = _no


AIRCON = {
    "en": dict(name="Air conditioning", intro="Please do not leave the air conditioning running when you are away from the unit.",
               items=["Turn off the air conditioning when you leave.", "You may use the ceiling fans instead."]),
    "zh": dict(name="空调使用", intro="离开房间时，请勿让空调一直运行。",
               items=["离开时请关闭空调。", "可以改用吊扇（天花板风扇）。"]),
    "hi": dict(name="एयर कंडीशनर", intro="जब आप घर पर न हों, तो एयर कंडीशनर चालू न छोड़ें।",
               items=["बाहर जाते समय एयर कंडीशनर बंद करें।", "इसकी जगह सीलिंग फैन (छत का पंखा) चला सकते हैं।"]),
    "es": dict(name="Aire acondicionado", intro="Por favor, no deje el aire acondicionado encendido cuando no esté en la unidad.",
               items=["Apague el aire acondicionado al salir.", "Puede utilizar los ventiladores de techo en su lugar."]),
    "fr": dict(name="Climatisation", intro="Merci de ne pas laisser la climatisation en marche lorsque vous n'êtes pas dans le logement.",
               items=["Éteignez la climatisation en quittant le logement.", "Vous pouvez utiliser les ventilateurs de plafond à pales à la place."]),
}
for _code, _d in AIRCON.items():
    C[_code]["aircon"] = _d
TOPIC_ORDER.append("aircon")

# Le logement fait partie de la zone non-fumeur : amende possible.
SMOKE_UNIT = {
    "en": "The unit is included in the non-smoking zone. Smoking inside the unit risks a fine.",
    "zh": "居住单元也属于禁烟区。在单元内吸烟可能会被罚款。",
    "hi": "यूनिट (घर) भी धूम्रपान निषेध क्षेत्र में शामिल है। यहाँ धूम्रपान करने पर जुर्माना लग सकता है।",
    "es": "La unidad (departamento) está incluida en la zona libre de humo. Fumar en ella puede conllevar una multa.",
    "fr": "Le logement est inclus dans la zone non-fumeur. Fumer dans le logement risque une amende.",
}
for _code, _txt in SMOKE_UNIT.items():
    C[_code]["smoking"]["items"] = [_txt]



INSTA = "https://instagram.com/kili_gaud"
CREDIT = {"en": "Designed by Kiliam", "zh": "设计：Kiliam", "hi": "डिज़ाइन: Kiliam", "es": "Diseñado por Kiliam", "fr": "Conçu par Kiliam"}


def esc(s):
    return html.escape(s, quote=True)


def big_logo(base=""):
    return f'<img class="logo-big" src="{base}assets/logo-403.png" alt="403 · Playa del Carmen · Résidence 35" width="460">'


def head(code, title, base):
    return f"""<!doctype html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<link rel="stylesheet" href="{base}assets/style.css">
</head>
<body>
"""


def switcher(code, topic):
    links = []
    for c, native in LANGS:
        cur = ' aria-current="page"' if c == code else ""
        href = f"../{c}/{topic}.html"
        links.append(f'<a href="{href}" lang="{c}"{cur}>{esc(native)}</a>')
    return '<nav class="langs" aria-label="Language">' + "".join(links) + "</nav>"


def top(code, topic, base, brand=True):
    logo = f'<a class="brand" href="{base}index.html"><img src="{base}assets/logo-403.png" alt="Condo 403 - Le 35 Résidence urbaine" height="76"></a>' if brand else ""
    return f"""<header class="top">
{logo}
{switcher(code, topic)}
</header>
"""


def footer(code):
    u = UI[code]
    return f'<footer class="foot">Merci &nbsp;·&nbsp; Thank you &nbsp;·&nbsp; Gracias<br><span>{esc(u["managed"])}</span><br><span>{CREDIT[code]} · <a href="{INSTA}" target="_blank" rel="noopener">Instagram @kili_gaud</a></span></footer>\n</body>\n</html>\n'


def render_root():
    cards = "".join(
        f'<a class="lang-card" href="{c}/index.html" lang="{c}"><span class="native">{esc(n)}</span><span class="en">{esc(c.upper())}</span></a>'
        for c, n in LANGS)
    return head("fr", "Condo 403 - Le 35 Résidence urbaine", "") + f"""
<main class="root">
<section class="hero">
{big_logo()}

<h1>Welcome · 欢迎 · स्वागत · Bienvenido · Bienvenue</h1>
<p class="lede">Choose your language · 请选择语言 · भाषा चुनें · Elige tu idioma · Choisissez votre langue</p>
<div class="lang-grid">{cards}</div>
</section>
<section class="qr-block wrap">
<img src="assets/qr.png" alt="QR code · {esc(SITE_URL)}" width="220" height="220">
<div>
<p class="eyebrow">QR</p>
<p class="lede">Scan to open this guide · 扫码打开本指南 · इस गाइड को खोलने के लिए स्कैन करें · Escanea para abrir esta guía · Scannez pour ouvrir ce guide</p>
<p class="url"><code>{esc(SITE_URL)}</code></p>
</div>
</section>
<footer class="foot">Managed by Riviera Management · Administración de condominios<br><span>Condo 403 - Le 35 Résidence urbaine</span><br><span>Conçu par Kiliam · <a href="{INSTA}" target="_blank" rel="noopener">Instagram @kili_gaud</a></span></footer>
</main>
</body>
</html>
"""


def render_hub(code):
    u = UI[code]
    cards = "".join(
        f'<a class="topic-card" href="{t}.html"><span>{esc(C[code][t]["name"])}</span><span class="arrow" aria-hidden="true">→</span></a>'
        for t in TOPIC_ORDER)
    return head(code, f'Condo 403 - Le 35 · {u["home"]}', "../") + top(code, "index", "../", brand=False) + f"""
<main class="wrap">
{big_logo("../")}

<h1>{esc(u["welcome"])}</h1>
<p class="lede">{esc(u["choose"])}</p>
<div class="topic-grid">{cards}</div>
</main>
""" + footer(code)


def render_topic(code, topic):
    u = UI[code]
    d = C[code][topic]
    b = "../"
    out = [top(code, topic, b), '<main class="wrap">']
    out.append('')
    out.append('<p class="site-name">Condo 403 - Le 35 Résidence urbaine</p>')
    out.append(f'<h1>{esc(d["name"])}</h1>')
    if d.get("intro"):
        out.append(f'<p class="intro">{esc(d["intro"])}</p>')
    if d.get("hours"):
        out.append(f'<p class="badge"><span>{esc(u["hours"])}</span> {esc(d["hours"])}</p>')
    if d.get("poster"):
        src = f'{b}assets/posters/{d["poster"]}'
        poster_html = (f'<figure class="poster"><a href="{src}" target="_blank" rel="noopener"><img src="{src}" alt="{esc(d["name"])}"></a></figure>')
    if d.get("pdf"):
        out.append(f'<p><a class="btn" href="{b}assets/pdf/{d["pdf"]}" download>⤓ {esc(u["download"])}</a></p>')
    if d.get("allowed"):
        ok = "".join(f"<li>{esc(x)}</li>" for x in d["allowed"])
        no = "".join(f"<li>{esc(x)}</li>" for x in d["forbidden"])
        out.append(f'<div class="pair"><div class="ok"><h2>{esc(ALLOWED_LABEL[code])}</h2><ul>{ok}</ul></div>'
                   f'<div class="no"><h2>{esc(FORBIDDEN_LABEL[code])}</h2><ul>{no}</ul></div></div>')
    if d.get("steps"):
        out.append('<ol class="steps">')
        for title, bullets in d["steps"]:
            li = "".join(f"<li>{esc(x)}</li>" for x in bullets)
            out.append(f'<li class="step"><h2>{esc(title)}</h2><ul>{li}</ul></li>')
        out.append("</ol>")
    if d.get("items"):
        li = "".join(f"<li>{esc(x)}</li>" for x in d["items"])
        out.append(f'<ol class="rules">{li}</ol>')
    if d.get("important"):
        li = "".join(f"<li>{esc(x)}</li>" for x in d["important"])
        out.append(f'<aside class="notice"><h2>{esc(u["important"])}</h2><ul>{li}</ul></aside>')
    if d.get("poster"):
        out.append(poster_html)  # l'image vient après les informations
    out.append(f'<nav class="backbar"><a class="backlink" href="index.html">← {esc(u["back"])}</a>'
               f'<span>Merci · Thank you · Gracias</span></nav>')
    out.append("</main>")
    return head(code, f'{d["name"]} · Condo 403 - Le 35', b) + "\n".join(out) + "\n" + footer(code)


CSS = """:root{
  --ink: oklch(22% 0.04 255);
  --ink-soft: oklch(34% 0.035 255);
  --paper: oklch(96.5% 0.012 85);
  --card: oklch(99% 0.005 85);
  --gold: oklch(66% 0.11 80);
  --muted: oklch(45% 0.02 255);
  --line: oklch(86% 0.02 80);
}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font-family:ui-sans-serif,system-ui,-apple-system,"Helvetica Neue",sans-serif;line-height:1.55;font-size:17px}
h1,h2{font-family:ui-serif,"New York",Georgia,serif;font-weight:500;letter-spacing:-.01em;line-height:1.1;margin:0}
h1{font-size:clamp(2.1rem,6vw,3.6rem);margin:.2em 0 .4em}
h2{font-size:1.2rem}
a{color:inherit}
.wrap,.root .hero{max-width:960px;margin:0 auto;padding:clamp(24px,5vw,56px) 16px}
.eyebrow{text-transform:uppercase;letter-spacing:.2em;font-size:.72rem;color:var(--gold);margin:0 0 .6em}
.eyebrow a{text-decoration:none;color:var(--gold)}
.lede{color:var(--muted);margin:0 0 1.2em}
.intro{font-size:1.1rem;max-width:44ch;color:var(--ink-soft)}
.top{background:var(--ink);color:#f4efe6;padding:14px 16px;display:flex;flex-wrap:wrap;gap:12px 20px;align-items:center;justify-content:space-between}
.brand{font-family:ui-serif,"New York",Georgia,serif;font-size:1.3rem;text-decoration:none;letter-spacing:.02em}
.brand small{display:block;font-family:ui-sans-serif,system-ui,sans-serif;font-size:.65rem;letter-spacing:.2em;text-transform:uppercase;opacity:.7}
.langs{display:flex;flex-wrap:wrap;gap:6px}
.langs a{font-size:.85rem;padding:5px 11px;border:1px solid oklch(60% 0.03 255);border-radius:999px;text-decoration:none;opacity:.85}
.langs a[aria-current="page"]{background:var(--gold);border-color:var(--gold);color:var(--ink);opacity:1}
.hero{padding-bottom:12px}
.lang-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px;margin-top:28px}
.lang-card,.topic-card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px;text-decoration:none;display:flex;justify-content:space-between;align-items:baseline;gap:10px;transition:transform .2s,border-color .2s}
.lang-card:hover,.topic-card:hover{transform:translateY(-2px);border-color:var(--gold)}
.native{font-family:ui-serif,"New York",Georgia,serif;font-size:1.5rem}
.en{font-size:.72rem;letter-spacing:.18em;color:var(--muted)}
.topic-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin-top:24px}
.topic-card span:first-child{font-family:ui-serif,"New York",Georgia,serif;font-size:1.2rem}
.arrow{color:var(--gold);font-size:1.2rem}
.qr-block{display:flex;flex-wrap:wrap;gap:24px;align-items:center;border-top:1px solid var(--line)}
.qr-block img{background:#fff;padding:12px;border-radius:12px;border:1px solid var(--line)}
.url code{font-size:.9rem;background:var(--card);padding:4px 8px;border-radius:6px}
.badge{display:inline-flex;gap:10px;align-items:baseline;background:var(--ink);color:#f4efe6;padding:8px 16px;border-radius:999px;margin:0 0 1.4em}
.badge span{font-size:.7rem;letter-spacing:.16em;text-transform:uppercase;color:var(--gold)}
.site-name{color:#e8795c;font-family:ui-serif,"New York",Georgia,serif;font-size:clamp(1.3rem,4vw,1.9rem);margin:0 0 6px;letter-spacing:.01em}
.logo-big{display:block;width:min(340px,64vw);height:auto;margin:0 0 6px}
.logo-caption{color:#e8795c;letter-spacing:.04em;font-size:clamp(1.05rem,3vw,1.5rem);margin:0 0 28px;font-family:ui-serif,"New York",Georgia,serif}
.brand img{display:block;background:#f4efe6;border-radius:12px;padding:6px 10px;height:76px;width:auto}
.poster{margin:24px 0}
.poster a{display:block}
.poster img{display:block;width:100%;max-width:880px;height:auto;margin:0 auto;border-radius:14px;box-shadow:0 24px 50px -24px oklch(22% .04 255/.45)}
.poster figcaption,.backbar{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;max-width:880px;margin:16px auto 0;padding:14px 18px;background:var(--ink);color:#f4efe6;border-radius:14px;font-size:.85rem;letter-spacing:.12em;text-transform:uppercase}
.backbar{margin-top:32px}
.backlink{color:var(--gold);text-decoration:none;font-weight:600;letter-spacing:.06em;text-transform:none;font-size:1rem}
.backlink:hover{text-decoration:underline}
.pair{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin:24px 0}
.pair>div{border-radius:14px;padding:20px;border:1px solid var(--line);background:var(--card)}
.pair .ok{border-top:4px solid var(--gold)}
.pair .no{border-top:4px solid oklch(55% 0.14 28)}
.pair ul{margin:0;padding-left:18px}
.btn{display:inline-block;background:var(--ink);color:#f4efe6;padding:12px 22px;border-radius:999px;text-decoration:none;margin:12px 0 20px}
.rules{list-style:none;counter-reset:r;padding:0;margin:24px 0;display:grid;gap:10px}
.rules li{counter-increment:r;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 18px 14px 56px;position:relative}
.rules li::before{content:counter(r);position:absolute;left:16px;top:50%;transform:translateY(-50%);width:26px;height:26px;border-radius:50%;background:var(--gold);color:var(--ink);font-size:.8rem;display:grid;place-items:center}
.steps{list-style:none;padding:0;margin:24px 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}
.step{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px}
.step h2{color:var(--ink);margin-bottom:10px}
.step ul{margin:0;padding-left:18px;color:var(--ink-soft);font-size:.95rem}
.step li{margin-bottom:6px}
.notice{background:oklch(93% 0.03 80);border:1px solid var(--line);border-radius:14px;padding:20px 22px;margin-top:24px}
.notice h2{color:var(--ink);margin-bottom:8px}
.notice ul{margin:0;padding-left:18px}
.foot{background:var(--ink);color:#f4efe6;text-align:center;padding:22px 16px;text-transform:uppercase;letter-spacing:.18em;font-size:.78rem;line-height:1.8}
.foot span{opacity:.6;letter-spacing:.12em}
@media (max-width:600px){.top{flex-direction:column;align-items:flex-start}body{font-size:16px}}
"""


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write(os.path.join(ROOT, "index.html"), render_root())
    write(os.path.join(ROOT, "assets", "style.css"), CSS)
    qrcode.make(SITE_URL).save(os.path.join(ROOT, "assets", "qr.png"))
    for code, _ in LANGS:
        write(os.path.join(ROOT, code, "index.html"), render_hub(code))
        for topic in TOPIC_ORDER:
            write(os.path.join(ROOT, code, f"{topic}.html"), render_topic(code, topic))
    print(f"Site généré : {ROOT}  ({len(LANGS) * (len(TOPIC_ORDER) + 1) + 1} pages)")


if __name__ == "__main__":
    main()
