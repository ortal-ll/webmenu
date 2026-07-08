"""Localized menu data for Fergana."""


def _t(ru, kk, en, zh):
    return {"ru": ru, "kk": kk, "en": en, "zh": zh}


def _ml(value):
    return _t(f"{value} мл", f"{value} мл", f"{value} ml", f"{value}毫升")


META = {
    "ru": {
        "lang": "ru",
        "title": "Fergana · Меню",
        "subtitle": "меню",
        "back": "← Языки",
        "notes": ["Обслуживание 10%", "Без свинины"],
    },
    "kk": {
        "lang": "kk",
        "title": "Fergana · Ас мәзірі",
        "subtitle": "ас мәзірі",
        "back": "← Тілдер",
        "notes": ["Қызмет көрсету 10%", "Шошқа еті берілмейді"],
    },
    "en": {
        "lang": "en",
        "title": "Fergana · Menu",
        "subtitle": "menu",
        "back": "← Languages",
        "notes": ["Service charge 10%", "No pork served"],
    },
    "zh": {
        "lang": "zh",
        "title": "Fergana · 菜单",
        "subtitle": "菜单",
        "back": "← 语言",
        "notes": ["服务费 10%", "不提供猪肉"],
    },
}


PACK = _t("пакет", "қаптама", "pack", "1包")
CAN = _t("банка", "қалбыр", "can", "1罐")
PIECE = _t("шт", "дана", "pc", "1块")
ONE_LITER = _t("1 л", "1 л", "1 L", "1升")


SECTIONS = [
    {
        "title": _t(
            "Салаты & Закуски",
            "Салаттар мен тіскебасарлар",
            "Salads & Appetizers",
            "沙拉与开胃菜",
        ),
        "layout": "default",
        "items": [
            {
                "name": _t(
                    "Салат «Фергана»",
                    "«Fergana» салаты",
                    "Fergana Salad",
                    "Fergana沙拉",
                ),
                "desc": _t(
                    "Телятина су-вид, микс зелени, горчично-медовая заправка. Рекомендация шеф-повара, блюдо без глютена.",
                    "Sous-vide тәсілімен піскен бұзау еті, көк шөп миксі, қыша-бал тұздығы. Шефтің ұсынысы, глютенсіз тағам.",
                    "Sous-vide veal, mixed greens, and honey-mustard dressing. Chef's recommendation; gluten-free.",
                    "低温慢煮小牛肉、混合生菜和蜂蜜芥末酱。主厨推荐，不含麸质。",
                ),
                "price": "2890 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Салат «Мархабат»",
                    "«Marhabat» салаты",
                    "Markhabat Salad",
                    "Markhabat沙拉",
                ),
                "desc": _t(
                    "Тёплый салат из конины, хрустящая зелень, яйцо, томаты, фирменный соус. Без глютена и лактозы.",
                    "Жылқы етінен жасалған жылы салат, қытырлақ көк, жұмыртқа, қызанақ және фирмалық тұздық. Глютенсіз әрі лактозасыз.",
                    "Warm horsemeat salad with crisp greens, egg, tomatoes, and signature sauce. Gluten-free and lactose-free.",
                    "温热马肉沙拉，配脆嫩蔬菜、鸡蛋、番茄和招牌酱汁。不含麸质和乳糖。",
                ),
                "price": "2890 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Салат «Сезам»",
                    "«Sezam» салаты",
                    "Sezam Salad",
                    "Sezam沙拉",
                ),
                "desc": _t(
                    "Берш, шампиньоны, помидоры черри, апельсины, виноград, микс из зелени. Без глютена.",
                    "Берш балығы, шампиньон, черри қызанақтары, апельсин, жүзім және көк шөп миксі. Глютенсіз.",
                    "Bersh fish, champignons, cherry tomatoes, oranges, grapes, and mixed greens. Gluten-free.",
                    "鲈科鱼柳、蘑菇、樱桃番茄、橙子、葡萄和混合生菜。不含麸质。",
                ),
                "price": "2890 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Салат «Ginger»",
                    "«Ginger» салаты",
                    "Ginger Salad",
                    "Ginger沙拉",
                ),
                "desc": _t(
                    "Сочная свекла с листьями руколы под имбирной заправкой и сыром «Салакис». Вегетарианское блюдо.",
                    "Шырынды қызылша, руккола жапырақтары, зімбір тұздығы және «Salakis» ірімшігі. Вегетариандық тағам.",
                    "Juicy beetroot with arugula, ginger dressing, and Salakis cheese. Vegetarian.",
                    "鲜嫩甜菜根配芝麻菜、姜味酱汁和Salakis奶酪。适合素食者。",
                ),
                "price": "2390 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Салат «Цезарь»",
                    "«Цезарь» салаты",
                    "Caesar Salad",
                    "凯撒沙拉",
                ),
                "desc": _t(
                    "Хрустящий айсберг, томаты, грудинка цыплёнка.",
                    "Қытырлақ айсберг салаты, қызанақ және балапан төс еті.",
                    "Crisp iceberg lettuce, tomatoes, and chicken breast.",
                    "脆爽生菜、番茄和鸡胸肉。",
                ),
                "price": "2390 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Восточный салат «Навруз»",
                    "Шығыс салаты «Navruz»",
                    "Navruz Salad",
                    "Navruz东方沙拉",
                ),
                "desc": _t(
                    "Сезонные овощи с нежным классическим сыром из козьего молока и зеленью. Без глютена.",
                    "Маусымдық көкөністер, ешкі сүтінен жасалған нәзік классикалық ірімшік және көк шөп. Глютенсіз.",
                    "Seasonal vegetables with delicate classic goat's milk cheese and herbs. Gluten-free.",
                    "时令蔬菜搭配细腻的经典山羊奶酪和香草。不含麸质。",
                ),
                "price": "2390 ₸",
                "volume": None,
            },
        ],
    },
    {
        "title": _t(
            "Холодные закуски",
            "Суық тіскебасарлар",
            "Cold Appetizers",
            "冷盘",
        ),
        "layout": "default",
        "items": [
            {
                "name": _t(
                    "Ассорти из сезонных овощей и зелени",
                    "Маусымдық көкөніс пен көк шөп ассортиі",
                    "Assorted Seasonal Vegetables",
                    "时令蔬菜拼盘",
                ),
                "desc": _t(
                    "Вегетарианское блюдо, без глютена.",
                    "Вегетариандық тағам, глютенсіз.",
                    "Vegetarian and gluten-free.",
                    "适合素食者，不含麸质。",
                ),
                "price": "3100 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Ассорти из грибов",
                    "Саңырауқұлақ ассортиі",
                    "Assorted Mushrooms",
                    "蘑菇拼盘",
                ),
                "desc": _t(
                    "Опята, маслята, шитаки. Вегетарианское блюдо, без глютена.",
                    "Опята, маслята және шиитаке. Вегетариандық тағам, глютенсіз.",
                    "Honey mushrooms, slippery jack mushrooms, and shiitake. Vegetarian and gluten-free.",
                    "蜜环菌、牛肝菌和香菇。适合素食者，不含麸质。",
                ),
                "price": "2500 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Трио Казы, Жая, Шужук",
                    "Қазы, жая, шұжық триосы",
                    "Trio of Kazy, Zhaya, and Shuzhuk",
                    "哈萨克马肉冷切三拼",
                ),
                "desc": _t(
                    "Три вида национальных конских деликатесов. Без глютена и лактозы.",
                    "Жылқы етінен жасалатын ұлттық деликатестің үш түрі. Глютенсіз әрі лактозасыз.",
                    "Three traditional horsemeat delicacies. Gluten-free and lactose-free.",
                    "三种传统马肉冷切美食。不含麸质和乳糖。",
                ),
                "price": "6300 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Ассорти из погребка",
                    "Тұздалған көкөніс ассортиі",
                    "Pickled Vegetables Mix",
                    "腌菜拼盘",
                ),
                "desc": _t(
                    "Маринованные грибы, квашеная капуста, корнишоны, помидоры черри, патиссоны. Вегетарианское блюдо, без глютена.",
                    "Маринадталған саңырауқұлақтар, ашытылған қырыққабат, корнишондар, черри қызанақтары және патиссондар. Вегетариандық тағам, глютенсіз.",
                    "Pickled mushrooms, sauerkraut, gherkins, cherry tomatoes, and pattypan squash. Vegetarian and gluten-free.",
                    "腌蘑菇、酸菜、小黄瓜、樱桃番茄和小圆南瓜。适合素食者，不含麸质。",
                ),
                "price": "2500 ₸",
                "volume": None,
            },
        ],
    },
    {
        "title": _t(
            "Горячие закуски",
            "Ыстық тіскебасарлар",
            "Hot Appetizers",
            "热前菜",
        ),
        "layout": "default",
        "items": [
            {
                "name": _t(
                    "Куриные крылышки «Баффало»",
                    "«Баффало» тауық қанаттары",
                    "Buffalo Chicken Wings",
                    "布法罗鸡翅",
                ),
                "desc": _t(
                    "С соусом «Баффало».",
                    "«Баффало» тұздығымен.",
                    "Served with Buffalo sauce.",
                    "配布法罗辣酱。",
                ),
                "price": "2300 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Говяжий язык",
                    "Сиыр тілі",
                    "Beef Tongue",
                    "牛舌",
                ),
                "desc": _t(
                    "Со сливочным соусом.",
                    "Кілегейлі тұздықпен.",
                    "Served with creamy sauce.",
                    "配奶油酱。",
                ),
                "price": "2800 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Самса с бульоном",
                    "Сорпамен берілетін самса",
                    "Samsa with Broth",
                    "配高汤的萨姆萨",
                ),
                "desc": _t(
                    "Жареные пирожки самса, идеально подаются с наваристым бульоном.",
                    "Қуырылған самса бәліштері қою сорпамен тамаша үйлеседі.",
                    "Fried samsa pastries, ideally served with rich broth.",
                    "油炸萨姆萨馅饼，搭配浓郁高汤更佳。",
                ),
                "price": "1650 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Самса овощная",
                    "Көкөністі самса",
                    "Vegetable Samsa",
                    "蔬菜萨姆萨",
                ),
                "desc": _t(
                    "Жареные пирожки с овощной начинкой. Вегетарианское блюдо.",
                    "Көкөніс салмасы бар қуырылған бәліштер. Вегетариандық тағам.",
                    "Fried pastries with vegetable filling. Vegetarian.",
                    "油炸蔬菜馅饼。适合素食者。",
                ),
                "price": "1650 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Мини чебуреки со сметаной",
                    "Қаймақпен берілетін шағын чебуректер",
                    "Mini Chebureki with Sour Cream",
                    "迷你切布列克配酸奶油",
                ),
                "desc": _t(
                    "Миниатюрные традиционные пирожки с мясной начинкой.",
                    "Ет салмасы бар шағын дәстүрлі бәліштер.",
                    "Mini traditional pastries with meat filling.",
                    "迷你传统肉馅炸饼。",
                ),
                "price": "1200 ₸",
                "volume": None,
            },
        ],
    },
    {
        "title": _t(
            "Основные блюда",
            "Негізгі тағамдар",
            "Main Courses",
            "主菜",
        ),
        "layout": "default",
        "items": [
            {
                "name": _t(
                    "Бес-бармак из конины",
                    "Жылқы етінен бесбармақ",
                    "Beshbarmak with Horsemeat",
                    "马肉别什巴尔马克",
                ),
                "desc": _t(
                    "Национальное блюдо (переводится как «Пять пальцев»), конина с домашней лапшой. Без лактозы.",
                    "Ұлттық тағам («бес саусақ» деген мағына береді): жылқы еті мен қолдан жасалған кеспе. Лактозасыз.",
                    "Traditional dish whose name means 'five fingers': horsemeat with homemade noodles. Lactose-free.",
                    "传统名菜，名字意为“五根手指”：马肉配手工面片。不含乳糖。",
                ),
                "price": "3990 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Плов «Фергана»",
                    "«Fergana» палауы",
                    "Fergana Plov",
                    "Fergana抓饭",
                ),
                "desc": _t(
                    "Говядина, нут, изюм, зира, подаётся с салатом из спелых томатов и репчатого лука. Без глютена и лактозы.",
                    "Сиыр еті, ноқат, мейіз, зира қосылып, піскен қызанақ пен пияз салатымен беріледі. Глютенсіз әрі лактозасыз.",
                    "Beef, chickpeas, raisins, and cumin, served with a salad of ripe tomatoes and onion. Gluten-free and lactose-free.",
                    "牛肉、鹰嘴豆、葡萄干和孜然，配熟番茄洋葱沙拉。不含麸质和乳糖。",
                ),
                "price": "2530 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Плов «Байрам»",
                    "«Bayram» палауы",
                    "Bayram Plov",
                    "Bayram抓饭",
                ),
                "desc": _t(
                    "Классический плов из баранины по многовековому рецепту, подаётся с салатом из спелых томатов и репчатого лука. Без глютена и лактозы.",
                    "Ғасырлар бойы сақталған рецепт бойынша дайындалған классикалық қой етінен палау, піскен қызанақ пен пияз салатымен беріледі. Глютенсіз әрі лактозасыз.",
                    "Classic lamb plov based on a centuries-old recipe, served with a salad of ripe tomatoes and onion. Gluten-free and lactose-free.",
                    "经典羊肉抓饭，采用传承多年的配方制作，配熟番茄洋葱沙拉。不含麸质和乳糖。",
                ),
                "price": "2800 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Лагман «Гуйру»",
                    "«Guyru» лағманы",
                    "Guyru Lagman",
                    "Guyru拌面",
                ),
                "desc": _t(
                    "Домашняя лапша с мясом и овощами. Острое блюдо.",
                    "Ет пен көкөніс қосылған қолдан жасалған кеспе. Ащы тағам.",
                    "Homemade noodles with meat and vegetables. Spicy.",
                    "手工面配肉和蔬菜。辣味。",
                ),
                "price": "2500 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Лагман «Цаумянь»",
                    "«Tsaumyan» лағманы",
                    "Tsaumyan Lagman",
                    "Tsaumyan炒面",
                ),
                "desc": _t(
                    "Жареная домашняя лапша с мясом и овощами. Острое блюдо.",
                    "Ет пен көкөніс қосылған қуырылған қолдан кеспе. Ащы тағам.",
                    "Stir-fried homemade noodles with meat and vegetables. Spicy.",
                    "炒制手工面配肉和蔬菜。辣味。",
                ),
                "price": "2500 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Лагман с овощами",
                    "Көкөністі лағман",
                    "Vegetable Lagman",
                    "蔬菜拉面",
                ),
                "desc": _t(
                    "Вегетарианское блюдо, без глютена, острое.",
                    "Вегетариандық тағам, глютенсіз, ащы.",
                    "Vegetarian, gluten-free, and spicy.",
                    "适合素食者，不含麸质，辣味。",
                ),
                "price": "2500 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Лагман из гречневой лапши",
                    "Қарақұмық кеспесінен лағман",
                    "Buckwheat Noodle Lagman",
                    "荞麦面拉面",
                ),
                "desc": _t(
                    "Гречневая лапша с мясом и овощами. Без глютена, острое, без лактозы.",
                    "Ет пен көкөніс қосылған қарақұмық кеспесі. Глютенсіз, ащы, лактозасыз.",
                    "Buckwheat noodles with meat and vegetables. Gluten-free, spicy, and lactose-free.",
                    "荞麦面配肉和蔬菜。不含麸质，辣味，不含乳糖。",
                ),
                "price": "2900 ₸",
                "volume": None,
            },
        ],
    },
    {
        "title": _t(
            "Манты & Стейки",
            "Манты мен стейктер",
            "Manti & Steaks",
            "曼特饺子与牛排",
        ),
        "layout": "default",
        "items": [
            {
                "name": _t(
                    "Манты с мясом и тыквой",
                    "Ет пен асқабақ қосылған манты",
                    "Manti with Meat and Pumpkin",
                    "牛肉南瓜曼特饺",
                ),
                "desc": _t(
                    "Сочные восточные манты с тыквой. Острое блюдо.",
                    "Асқабақ қосылған шырынды шығыс мәнтісі. Ащы тағам.",
                    "Juicy Eastern manti with pumpkin. Spicy.",
                    "多汁的东方风味南瓜肉馅曼特饺。辣味。",
                ),
                "price": "2300 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Манты с мясом",
                    "Етті манты",
                    "Manti with Meat",
                    "牛肉曼特饺",
                ),
                "desc": _t(
                    "Классический рецепт крупных восточных мант.",
                    "Ірі шығыс мәнтісінің классикалық рецепті.",
                    "Classic recipe for large Eastern manti.",
                    "经典大份东方风味曼特饺。",
                ),
                "price": "2300 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Грудка цыпленка",
                    "Балапан төс еті",
                    "Chicken Breast",
                    "鸡胸肉",
                ),
                "desc": _t(
                    "Под апельсиновым соусом. Без глютена.",
                    "Апельсин тұздығымен. Глютенсіз.",
                    "Served with orange sauce. Gluten-free.",
                    "配橙味酱汁。不含麸质。",
                ),
                "price": "2790 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Стейк «Шатобриан» из конины",
                    "Жылқы етінен «Шатобриан» стейкі",
                    "Horsemeat Chateaubriand Steak",
                    "马肉夏多布里昂牛排",
                ),
                "desc": _t(
                    "На гриле с соусом «турнедо». Без глютена.",
                    "Грильде дайындалып, «турнедо» тұздығымен беріледі. Глютенсіз.",
                    "Grilled and served with tournedos sauce. Gluten-free.",
                    "炭烤，配Tournedo酱汁。不含麸质。",
                ),
                "price": "5150 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Стейк «ПОРТО» из говядины",
                    "Сиыр етінен «PORTO» стейкі",
                    "PORTO Beef Steak",
                    "PORTO牛排",
                ),
                "desc": _t(
                    "С соусом портобелло. Без глютена.",
                    "Портобелло тұздығымен. Глютенсіз.",
                    "Served with portobello sauce. Gluten-free.",
                    "配波托贝洛蘑菇酱。不含麸质。",
                ),
                "price": "5150 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Рибай стейк из говядины",
                    "Сиыр етінен рибай стейкі",
                    "Beef Ribeye Steak",
                    "肋眼牛排",
                ),
                "desc": _t(
                    "Рекомендация шеф-повара. Без глютена и лактозы.",
                    "Шефтің ұсынысы. Глютенсіз әрі лактозасыз.",
                    "Chef's recommendation. Gluten-free and lactose-free.",
                    "主厨推荐。不含麸质和乳糖。",
                ),
                "price": "5150 ₸",
                "volume": None,
            },
        ],
    },
    {
        "title": _t("Рыба", "Балық тағамдары", "Fish", "鱼类菜肴"),
        "layout": "default",
        "items": [
            {
                "name": _t(
                    "Филе судака",
                    "Көксерке филесі",
                    "Pike-Perch Fillet",
                    "梭鲈鱼柳",
                ),
                "desc": _t(
                    "В сливочном соусе. Без глютена.",
                    "Кілегейлі тұздықта. Глютенсіз.",
                    "In creamy sauce. Gluten-free.",
                    "配奶油酱。不含麸质。",
                ),
                "price": "3390 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Форель радужная на гриле",
                    "Грильдегі кемпірқосақ форелі",
                    "Grilled Rainbow Trout",
                    "炭烤虹鳟鱼",
                ),
                "desc": _t(
                    "Без глютена и лактозы.",
                    "Глютенсіз әрі лактозасыз.",
                    "Gluten-free and lactose-free.",
                    "不含麸质和乳糖。",
                ),
                "price": "5850 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Филе семги на пару",
                    "Буға піскен албырт филесі",
                    "Steamed Salmon Fillet",
                    "清蒸三文鱼柳",
                ),
                "desc": _t(
                    "С каперсовым соусом. Без глютена.",
                    "Каперс тұздығымен. Глютенсіз.",
                    "Served with caper sauce. Gluten-free.",
                    "配刺山柑酱汁。不含麸质。",
                ),
                "price": "5850 ₸",
                "volume": None,
            },
        ],
    },
    {
        "title": _t("Супы", "Сорпалар", "Soups", "汤品"),
        "layout": "double-col",
        "col_split": 3,
        "items": [
            {
                "name": _t(
                    "Шурпа из баранины",
                    "Қой етінен шұрпа",
                    "Lamb Shurpa",
                    "羊肉舒尔帕汤",
                ),
                "desc": _t(
                    "Наваристый суп из баранины. Без глютена и лактозы.",
                    "Қой етінен дайындалған қою сорпа. Глютенсіз әрі лактозасыз.",
                    "Rich lamb soup. Gluten-free and lactose-free.",
                    "浓郁羊肉汤。不含麸质和乳糖。",
                ),
                "price": "1990 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "«Чучвара Ош»",
                    "«Chuchvara Osh»",
                    "Chuchvara Osh",
                    "Chuchvara Osh汤",
                ),
                "desc": _t(
                    "Традиционный суп с мясными равиоли. Без глютена.",
                    "Ет салмасы бар шағын қамыр түйіндері қосылған дәстүрлі сорпа. Глютенсіз.",
                    "Traditional soup with meat ravioli. Gluten-free.",
                    "传统肉馅小面团汤。不含麸质。",
                ),
                "price": "1990 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Суп «Нарын»",
                    "«Naryn» сорпасы",
                    "Naryn Soup",
                    "Naryn汤",
                ),
                "desc": _t(
                    "С кониной и лапшой. Без глютена.",
                    "Жылқы еті мен кеспемен. Глютенсіз.",
                    "With horsemeat and noodles. Gluten-free.",
                    "配马肉和面条。不含麸质。",
                ),
                "price": "1990 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Суп лапша куриная",
                    "Тауық кеспе сорпасы",
                    "Chicken Noodle Soup",
                    "鸡汤面",
                ),
                "desc": _t(
                    "Без глютена и лактозы.",
                    "Глютенсіз әрі лактозасыз.",
                    "Gluten-free and lactose-free.",
                    "不含麸质和乳糖。",
                ),
                "price": "1650 ₸",
                "volume": None,
            },
            {
                "name": _t("Борщ", "Борщ", "Borscht", "罗宋汤"),
                "desc": None,
                "price": "1650 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Суп-пюре из чечевицы",
                    "Жасымық крем-сорпасы",
                    "Lentil Cream Soup",
                    "扁豆浓汤",
                ),
                "desc": None,
                "price": "1650 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Лагман с бульоном",
                    "Сорпалы лағман",
                    "Lagman with Broth",
                    "汤面拉面",
                ),
                "desc": _t(
                    "Без глютена.",
                    "Глютенсіз.",
                    "Gluten-free.",
                    "不含麸质。",
                ),
                "price": "2500 ₸",
                "volume": None,
            },
        ],
    },
    {
        "title": _t(
            "Гарниры & Шашлык",
            "Гарнирлер мен шашлық",
            "Sides & Shashlik",
            "配菜与烤串",
        ),
        "layout": "default",
        "items": [
            {
                "name": _t("Рис припущенный", "Буға піскен күріш", "Steamed Rice", "蒸米饭"),
                "desc": _t(
                    "Без глютена и лактозы.",
                    "Глютенсіз әрі лактозасыз.",
                    "Gluten-free and lactose-free.",
                    "不含麸质和乳糖。",
                ),
                "price": "800 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Картофельное пюре",
                    "Картоп езбесі",
                    "Mashed Potatoes",
                    "土豆泥",
                ),
                "desc": _t(
                    "Без лактозы.",
                    "Лактозасыз.",
                    "Lactose-free.",
                    "不含乳糖。",
                ),
                "price": "800 ₸",
                "volume": None,
            },
            {
                "name": _t("Картофель фри", "Фри картобы", "French Fries", "炸薯条"),
                "desc": None,
                "price": "800 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Овощи гриль",
                    "Грильдегі көкөністер",
                    "Grilled Vegetables",
                    "烤蔬菜",
                ),
                "desc": _t(
                    "Вегетарианское блюдо, без глютена, острое.",
                    "Вегетариандық тағам, глютенсіз, ащы.",
                    "Vegetarian, gluten-free, and spicy.",
                    "适合素食者，不含麸质，辣味。",
                ),
                "price": "1590 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Цветная капуста в сливочном соусе",
                    "Кілегейлі тұздықтағы гүлді қырыққабат",
                    "Cauliflower in Cream Sauce",
                    "奶油酱花椰菜",
                ),
                "desc": _t(
                    "Без лактозы.",
                    "Лактозасыз.",
                    "Lactose-free.",
                    "不含乳糖。",
                ),
                "price": "1590 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Шашлык из баранины",
                    "Қой етінен шашлық",
                    "Lamb Shashlik",
                    "羊肉烤串",
                ),
                "desc": _t(
                    "Без глютена и лактозы.",
                    "Глютенсіз әрі лактозасыз.",
                    "Gluten-free and lactose-free.",
                    "不含麸质和乳糖。",
                ),
                "price": "2900 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Шашлык из бараньей корейки",
                    "Қой каресінен шашлық",
                    "Lamb Rack Shashlik",
                    "羊排烤串",
                ),
                "desc": _t(
                    "Без глютена и лактозы.",
                    "Глютенсіз әрі лактозасыз.",
                    "Gluten-free and lactose-free.",
                    "不含麸质和乳糖。",
                ),
                "price": "2900 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Шашлык из куриных крылышек",
                    "Тауық қанаттарынан шашлық",
                    "Chicken Wing Shashlik",
                    "鸡翅烤串",
                ),
                "desc": _t(
                    "Без глютена и лактозы.",
                    "Глютенсіз әрі лактозасыз.",
                    "Gluten-free and lactose-free.",
                    "不含麸质和乳糖。",
                ),
                "price": "2300 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Шашлык из курицы",
                    "Тауықтан шашлық",
                    "Chicken Shashlik",
                    "鸡肉烤串",
                ),
                "desc": _t(
                    "Без глютена и лактозы.",
                    "Глютенсіз әрі лактозасыз.",
                    "Gluten-free and lactose-free.",
                    "不含麸质和乳糖。",
                ),
                "price": "2300 ₸",
                "volume": None,
            },
            {
                "name": _t("Люля-кебаб", "Люля-кебаб", "Lula Kebab", "卢拉烤肉串"),
                "desc": _t(
                    "Рубленые мясные шашлычки. Острое блюдо, без глютена и лактозы.",
                    "Туралған еттен жасалған шашлық. Ащы тағам, глютенсіз әрі лактозасыз.",
                    "Minced meat skewers. Spicy, gluten-free, and lactose-free.",
                    "碎肉烤串。辣味，不含麸质和乳糖。",
                ),
                "price": "2900 ₸",
                "volume": None,
            },
        ],
    },
    {
        "title": _t(
            "Паста & Пицца",
            "Паста мен пицца",
            "Pasta & Pizza",
            "意面与披萨",
        ),
        "layout": "default",
        "items": [
            {
                "name": _t(
                    "Домашняя паста «Болоньезе»",
                    "Үй пастасы «Bolognese»",
                    "Homemade Bolognese Pasta",
                    "自制肉酱意面",
                ),
                "desc": None,
                "price": "2750 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Тальятелле с курицей и «Альфредо»",
                    "Тауық еті мен «Alfredo» қосылған тальятелле",
                    "Tagliatelle with Chicken and Alfredo",
                    "鸡肉阿尔弗雷多宽面",
                ),
                "desc": _t(
                    "Шампиньоны, белые грибы, куриное филе, сыр «Грано-падано» и сливки.",
                    "Шампиньон, ақ саңырауқұлақ, тауық филесі, «Grano Padano» ірімшігі және кілегей.",
                    "Champignons, porcini mushrooms, chicken fillet, Grano Padano cheese, and cream.",
                    "蘑菇、牛肝菌、鸡柳、Grano Padano奶酪和奶油。",
                ),
                "price": "2750 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Пицца «Маргарита»",
                    "«Margherita» пиццасы",
                    "Margherita Pizza",
                    "玛格丽塔披萨",
                ),
                "desc": None,
                "price": "2750 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Пицца с грудкой цыплёнка и свежими шампиньонами",
                    "Балапан төс еті мен жаңа шампиньон қосылған пицца",
                    "Pizza with Chicken Breast and Fresh Champignons",
                    "鸡胸肉鲜蘑菇披萨",
                ),
                "desc": None,
                "price": "2750 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Пицца «Болоньез»",
                    "«Bolognese» пиццасы",
                    "Bolognese Pizza",
                    "博洛尼亚披萨",
                ),
                "desc": None,
                "price": "2750 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Пицца «Салями»",
                    "«Salami» пиццасы",
                    "Salami Pizza",
                    "萨拉米披萨",
                ),
                "desc": None,
                "price": "2750 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Чизбургер из говядины",
                    "Сиыр етінен чизбургер",
                    "Beef Cheeseburger",
                    "牛肉芝士汉堡",
                ),
                "desc": None,
                "price": "2750 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Чизбургер из курицы",
                    "Тауық етінен чизбургер",
                    "Chicken Cheeseburger",
                    "鸡肉芝士汉堡",
                ),
                "desc": None,
                "price": "2700 ₸",
                "volume": None,
            },
        ],
    },
    {
        "title": _t("Десерты", "Десерттер", "Desserts", "甜点"),
        "layout": "default",
        "items": [
            {
                "name": _t("Тирамису", "Тирамису", "Tiramisu", "提拉米苏"),
                "desc": None,
                "price": "1700 ₸",
                "volume": None,
            },
            {
                "name": _t("Чизкейк", "Чизкейк", "Cheesecake", "芝士蛋糕"),
                "desc": None,
                "price": "1700 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Пирожное «Черный лес»",
                    "«Қара орман» пирожныйы",
                    "Black Forest Cake",
                    "黑森林蛋糕",
                ),
                "desc": None,
                "price": "1700 ₸",
                "volume": None,
            },
            {
                "name": _t("Мороженое", "Балмұздақ", "Ice Cream", "冰淇淋"),
                "desc": None,
                "price": "1200 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Шоколадно-банановое пирожное",
                    "Шоколадты-бананды пирожный",
                    "Chocolate Banana Cake",
                    "巧克力香蕉蛋糕",
                ),
                "desc": None,
                "price": "1700 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Фруктовое ассорти",
                    "Жеміс ассортиі",
                    "Fruit Assortment",
                    "水果拼盘",
                ),
                "desc": _t(
                    "Вегетарианское блюдо, без глютена.",
                    "Вегетариандық тағам, глютенсіз.",
                    "Vegetarian and gluten-free.",
                    "适合素食者，不含麸质。",
                ),
                "price": "2300 ₸",
                "volume": None,
            },
            {
                "name": _t(
                    "Яблочный штрудель",
                    "Алмалы штрудель",
                    "Apple Strudel",
                    "苹果卷",
                ),
                "desc": None,
                "price": "1700 ₸",
                "volume": None,
            },
        ],
    },
    {
        "title": _t("Коктейли", "Коктейльдер", "Cocktails", "鸡尾酒"),
        "layout": "default",
        "items": [
            {"name": _t("Margarita", "Margarita", "Margarita", "Margarita"), "desc": None, "price": "2300 ₸", "volume": None},
            {"name": _t("Mojito", "Mojito", "Mojito", "Mojito"), "desc": None, "price": "2300 ₸", "volume": None},
            {"name": _t("Long Island", "Long Island", "Long Island", "Long Island"), "desc": None, "price": "2300 ₸", "volume": None},
        ],
    },
    {
        "title": _t(
            "Безалкогольные коктейли",
            "Алкогольсіз коктейльдер",
            "Non-Alcoholic Cocktails",
            "无酒精鸡尾酒",
        ),
        "layout": "default",
        "items": [
            {
                "name": _t(
                    "Апельсиновый смузи",
                    "Апельсин смузиі",
                    "Orange Smoothie",
                    "橙子冰沙",
                ),
                "desc": None,
                "price": "1500 ₸",
                "volume": _ml(250),
            },
            {
                "name": _t(
                    "Клубничный смузи",
                    "Құлпынай смузиі",
                    "Strawberry Smoothie",
                    "草莓冰沙",
                ),
                "desc": None,
                "price": "1500 ₸",
                "volume": _ml(250),
            },
            {
                "name": _t("Лимонад", "Лимонад", "Lemonade", "柠檬汽水"),
                "desc": None,
                "price": "1800 ₸",
                "volume": ONE_LITER,
            },
            {
                "name": _t("Pepsi", "Pepsi", "Pepsi", "Pepsi"),
                "desc": None,
                "price": "800 ₸",
                "volume": _ml(500),
            },
        ],
    },
    {
        "title": _t("Милкшейки", "Милкшейктер", "Milkshakes", "奶昔"),
        "layout": "default",
        "items": [
            {
                "name": _t(
                    "Шоколадный милкшейк",
                    "Шоколадты сүт коктейлі",
                    "Chocolate Milkshake",
                    "巧克力奶昔",
                ),
                "desc": None,
                "price": "1500 ₸",
                "volume": _ml(200),
            },
            {
                "name": _t(
                    "Ванильный милкшейк",
                    "Ванильді сүт коктейлі",
                    "Vanilla Milkshake",
                    "香草奶昔",
                ),
                "desc": None,
                "price": "1500 ₸",
                "volume": _ml(200),
            },
            {
                "name": _t(
                    "Банановый милкшейк",
                    "Бананды сүт коктейлі",
                    "Banana Milkshake",
                    "香蕉奶昔",
                ),
                "desc": None,
                "price": "1500 ₸",
                "volume": _ml(200),
            },
        ],
    },
    {
        "title": _t(
            "Свежевыжатые соки",
            "Жаңа сығылған шырындар",
            "Fresh Juices",
            "鲜榨果汁",
        ),
        "layout": "default",
        "items": [
            {
                "name": _t(
                    "Морковный фреш",
                    "Сәбіз шырыны",
                    "Fresh Carrot Juice",
                    "鲜榨胡萝卜汁",
                ),
                "desc": None,
                "price": "1750 ₸",
                "volume": _ml(250),
            },
            {
                "name": _t(
                    "Яблочный фреш",
                    "Алма шырыны",
                    "Fresh Apple Juice",
                    "鲜榨苹果汁",
                ),
                "desc": None,
                "price": "1750 ₸",
                "volume": _ml(250),
            },
            {
                "name": _t(
                    "Апельсиновый фреш",
                    "Апельсин шырыны",
                    "Fresh Orange Juice",
                    "鲜榨橙汁",
                ),
                "desc": None,
                "price": "1750 ₸",
                "volume": _ml(250),
            },
        ],
    },
    {
        "title": _t(
            "Вода и напитки",
            "Су мен сусындар",
            "Water & Soft Drinks",
            "水与饮料",
        ),
        "layout": "default",
        "items": [
            {
                "name": _t("Red Bull", "Red Bull", "Red Bull", "Red Bull"),
                "desc": None,
                "price": "1800 ₸",
                "volume": _ml(250),
            },
            {
                "name": _t("Borjomi", "Borjomi", "Borjomi", "Borjomi"),
                "desc": None,
                "price": "1200 ₸",
                "volume": _ml(500),
            },
            {
                "name": _t(
                    "Фруктовый сок",
                    "Жеміс шырыны",
                    "Fruit Juice",
                    "果汁",
                ),
                "desc": None,
                "price": "800 ₸",
                "volume": _ml(200),
            },
            {
                "name": _t(
                    "Pepsi / Mirinda / 7up",
                    "Pepsi / Mirinda / 7up",
                    "Pepsi / Mirinda / 7up",
                    "Pepsi / Mirinda / 7up",
                ),
                "desc": None,
                "price": "600 ₸",
                "volume": _ml(250),
            },
            {
                "name": _t("Тоник", "Тоник", "Tonic", "汤力水"),
                "desc": None,
                "price": "600 ₸",
                "volume": _ml(330),
            },
            {
                "name": _t("Вода", "Су", "Water", "饮用水"),
                "desc": None,
                "price": "700 ₸",
                "volume": _ml(500),
            },
        ],
    },
    {
        "title": _t(
            "Вермут / Аперитив",
            "Вермут / Аперитив",
            "Vermouth / Aperitif",
            "味美思 / 开胃酒",
        ),
        "layout": "default",
        "items": [
            {
                "name": _t(
                    "Martini Bianco / Rosso / Extra Dry",
                    "Martini Bianco / Rosso / Extra Dry",
                    "Martini Bianco / Rosso / Extra Dry",
                    "Martini Bianco / Rosso / Extra Dry",
                ),
                "desc": None,
                "price": "1850 ₸",
                "volume": _ml(100),
            },
            {
                "name": _t("Campari", "Campari", "Campari", "Campari"),
                "desc": None,
                "price": "2500 ₸",
                "volume": _ml(100),
            },
        ],
    },
    {
        "title": _t("Водка", "Арақ", "Vodka", "伏特加"),
        "layout": "default",
        "items": [
            {"name": _t("Finlandia", "Finlandia", "Finlandia", "Finlandia"), "desc": None, "price": "1750 ₸", "volume": _ml(50)},
            {"name": _t("Absolut", "Absolut", "Absolut", "Absolut"), "desc": None, "price": "1750 ₸", "volume": _ml(50)},
            {"name": _t("Russian Standard", "Russian Standard", "Russian Standard", "Russian Standard"), "desc": None, "price": "1750 ₸", "volume": _ml(50)},
            {"name": _t("Kyzylzhar Legend", "Kyzylzhar Legend", "Kyzylzhar Legend", "Kyzylzhar Legend"), "desc": None, "price": "990 ₸", "volume": _ml(50)},
            {"name": _t("Qstan", "Qstan", "Qstan", "Qstan"), "desc": None, "price": "990 ₸", "volume": _ml(50)},
        ],
    },
    {
        "title": _t(
            "Текила / Ром / Джин",
            "Текила / Ром / Джин",
            "Tequila / Rum / Gin",
            "龙舌兰 / 朗姆 / 金酒",
        ),
        "layout": "default",
        "items": [],
        "subsections": [
            {
                "title": _t("Текила", "Текила", "Tequila", "龙舌兰"),
                "items": [
                    {
                        "name": _t(
                            "Olmeca Blanco / Gold",
                            "Olmeca Blanco / Gold",
                            "Olmeca Blanco / Gold",
                            "Olmeca Blanco / Gold",
                        ),
                        "desc": None,
                        "price": "1800 ₸",
                        "volume": _ml(50),
                    }
                ],
            },
            {
                "title": _t("Ром", "Ром", "Rum", "朗姆"),
                "items": [
                    {
                        "name": _t("Aperol", "Aperol", "Aperol", "Aperol"),
                        "desc": None,
                        "price": "1800 ₸",
                        "volume": _ml(50),
                    },
                    {
                        "name": _t(
                            "Bacardi Gold / Silver / Black",
                            "Bacardi Gold / Silver / Black",
                            "Bacardi Gold / Silver / Black",
                            "Bacardi Gold / Silver / Black",
                        ),
                        "desc": None,
                        "price": "1800 ₸",
                        "volume": _ml(50),
                    },
                ],
            },
            {
                "title": _t("Джин", "Джин", "Gin", "金酒"),
                "items": [
                    {
                        "name": _t("Beefeater", "Beefeater", "Beefeater", "Beefeater"),
                        "desc": None,
                        "price": "1900 ₸",
                        "volume": _ml(50),
                    }
                ],
            },
        ],
    },
    {
        "title": _t("Коньяк", "Коньяк", "Cognac", "干邑"),
        "layout": "default",
        "items": [
            {"name": _t("Hennessy VSOP", "Hennessy VSOP", "Hennessy VSOP", "Hennessy VSOP"), "desc": None, "price": "6300 ₸", "volume": _ml(50)},
            {"name": _t("Hennessy VS", "Hennessy VS", "Hennessy VS", "Hennessy VS"), "desc": None, "price": "3900 ₸", "volume": _ml(50)},
            {"name": _t("Zhenis", "Zhenis", "Zhenis", "Zhenis"), "desc": None, "price": "3300 ₸", "volume": _ml(50)},
            {"name": _t("Ararat 5*", "Ararat 5*", "Ararat 5*", "Ararat 5*"), "desc": None, "price": "1880 ₸", "volume": _ml(50)},
        ],
    },
    {
        "title": _t("Виски", "Виски", "Whisky", "威士忌"),
        "layout": "default",
        "items": [],
        "subsections": [
            {
                "title": _t("Шотландия", "Шотландия", "Scotland", "苏格兰"),
                "items": [
                    {"name": _t("Macallan 12 YO", "Macallan 12 YO", "Macallan 12 YO", "Macallan 12 YO"), "desc": None, "price": "6900 ₸", "volume": _ml(50)},
                    {"name": _t("Chivas Regal 18 YO", "Chivas Regal 18 YO", "Chivas Regal 18 YO", "Chivas Regal 18 YO"), "desc": None, "price": "6300 ₸", "volume": _ml(50)},
                    {"name": _t("Chivas Regal 12 YO", "Chivas Regal 12 YO", "Chivas Regal 12 YO", "Chivas Regal 12 YO"), "desc": None, "price": "3700 ₸", "volume": _ml(50)},
                    {"name": _t("Johnnie Walker Black Label", "Johnnie Walker Black Label", "Johnnie Walker Black Label", "Johnnie Walker Black Label"), "desc": None, "price": "3750 ₸", "volume": _ml(50)},
                    {"name": _t("Johnnie Walker Red Label", "Johnnie Walker Red Label", "Johnnie Walker Red Label", "Johnnie Walker Red Label"), "desc": None, "price": "2530 ₸", "volume": _ml(50)},
                ],
            },
            {
                "title": _t("Ирландия", "Ирландия", "Ireland", "爱尔兰"),
                "items": [
                    {"name": _t("Jameson Irish Whiskey", "Jameson Irish Whiskey", "Jameson Irish Whiskey", "Jameson Irish Whiskey"), "desc": None, "price": "2500 ₸", "volume": _ml(50)},
                ],
            },
            {
                "title": _t("США", "АҚШ", "USA", "美国"),
                "items": [
                    {"name": _t("Jack Daniel's", "Jack Daniel's", "Jack Daniel's", "Jack Daniel's"), "desc": None, "price": "2500 ₸", "volume": _ml(50)},
                ],
            },
        ],
    },
    {
        "title": _t(
            "Ликёры / Пиво",
            "Ликерлер / Сыра",
            "Liqueurs / Beer",
            "利口酒 / 啤酒",
        ),
        "layout": "default",
        "items": [],
        "subsections": [
            {
                "title": _t("Ликёры", "Ликерлер", "Liqueurs", "利口酒"),
                "items": [
                    {"name": _t("Bailey's", "Bailey's", "Bailey's", "Bailey's"), "desc": None, "price": "1700 ₸", "volume": _ml(50)},
                    {"name": _t("Sambuca Borghetti", "Sambuca Borghetti", "Sambuca Borghetti", "Sambuca Borghetti"), "desc": None, "price": "1700 ₸", "volume": _ml(50)},
                ],
            },
            {
                "title": _t(
                    "Разливное пиво",
                    "Құйма сыра",
                    "Draft Beer",
                    "生啤",
                ),
                "items": [
                    {
                        "name": _t(
                            "Местное разливное пиво",
                            "Жергілікті құйма сыра",
                            "Local Draft Beer",
                            "本地生啤",
                        ),
                        "desc": None,
                        "price": "1200 ₸",
                        "volume": _ml(500),
                    },
                    {
                        "name": _t(
                            "Местное разливное пиво",
                            "Жергілікті құйма сыра",
                            "Local Draft Beer",
                            "本地生啤",
                        ),
                        "desc": None,
                        "price": "900 ₸",
                        "volume": _ml(330),
                    },
                ],
            },
            {
                "title": _t(
                    "Бутылочное пиво",
                    "Бөтелкедегі сыра",
                    "Bottled Beer",
                    "瓶装啤酒",
                ),
                "items": [
                    {"name": _t("Miller", "Miller", "Miller", "Miller"), "desc": None, "price": "1450 ₸", "volume": _ml(500)},
                    {"name": _t("Heineken", "Heineken", "Heineken", "Heineken"), "desc": None, "price": "1450 ₸", "volume": _ml(500)},
                    {"name": _t("Carlsberg", "Carlsberg", "Carlsberg", "Carlsberg"), "desc": None, "price": "1450 ₸", "volume": _ml(500)},
                    {
                        "name": _t(
                            "Heineken безалкогольное",
                            "Heineken алкогольсіз",
                            "Heineken Non-Alcoholic",
                            "Heineken无酒精",
                        ),
                        "desc": None,
                        "price": "1450 ₸",
                        "volume": _ml(500),
                    },
                ],
            },
        ],
    },
    {
        "title": _t("Кофе / Чай", "Кофе / Шай", "Coffee / Tea", "咖啡 / 茶"),
        "layout": "default",
        "items": [],
        "subsections": [
            {
                "title": _t("Кофе", "Кофе", "Coffee", "咖啡"),
                "items": [
                    {"name": _t("Эспрессо", "Эспрессо", "Espresso", "意式浓缩"), "desc": None, "price": "950 ₸", "volume": _ml(30)},
                    {"name": _t("Двойной эспрессо", "Қос эспрессо", "Double Espresso", "双份意式浓缩"), "desc": None, "price": "950 ₸", "volume": _ml(60)},
                    {"name": _t("Американо", "Американо", "Americano", "美式咖啡"), "desc": None, "price": "950 ₸", "volume": _ml(150)},
                    {"name": _t("Латте", "Латте", "Latte", "拿铁"), "desc": None, "price": "1400 ₸", "volume": _ml(200)},
                    {"name": _t("Капучино", "Капучино", "Cappuccino", "卡布奇诺"), "desc": None, "price": "1400 ₸", "volume": _ml(150)},
                ],
            },
            {
                "title": _t(
                    "Листовой чай, 700 мл",
                    "Жапырақты шай, 700 мл",
                    "Loose-Leaf Tea, 700 ml",
                    "散叶茶，700毫升",
                ),
                "items": [
                    {"name": _t("Ассам", "Ассам", "Assam", "阿萨姆红茶"), "desc": None, "price": "1400 ₸", "volume": None},
                    {"name": _t("Эрл Грей", "Earl Grey", "Earl Grey", "伯爵茶"), "desc": None, "price": "1400 ₸", "volume": None},
                    {"name": _t("Китайский жасмин", "Қытай жасмині", "Chinese Jasmine", "中国茉莉花茶"), "desc": None, "price": "1400 ₸", "volume": None},
                    {"name": _t("Сенча", "Сенча", "Sencha", "煎茶"), "desc": None, "price": "1400 ₸", "volume": None},
                    {"name": _t("Японская липа", "Жапон жөкесі", "Japanese Linden", "日本椴花茶"), "desc": None, "price": "1400 ₸", "volume": None},
                    {"name": _t("Семь самураев", "Жеті самурай", "Seven Samurai", "七武士茶"), "desc": None, "price": "1400 ₸", "volume": None},
                    {"name": _t("Ташкентский чай", "Ташкент шайы", "Tashkent Tea", "塔什干茶"), "desc": None, "price": "1400 ₸", "volume": None},
                ],
            },
            {
                "title": _t("Дополнительно", "Қосымша", "Extras", "加点"),
                "items": [
                    {
                        "name": _t("Фисташки", "Пісте", "Pistachios", "开心果"),
                        "desc": None,
                        "price": "1000 ₸",
                        "volume": PACK,
                    },
                    {
                        "name": _t("Чипсы", "Чипсы", "Chips", "薯片"),
                        "desc": None,
                        "price": "1400 ₸",
                        "volume": CAN,
                    },
                    {
                        "name": _t("Шоколад", "Шоколад", "Chocolate", "巧克力"),
                        "desc": None,
                        "price": "1400 ₸",
                        "volume": PIECE,
                    },
                ],
            },
        ],
    },
    {
        "title": _t(
            "Вина по бокалам",
            "Стақанмен берілетін шарап",
            "Wine by the Glass",
            "杯装葡萄酒",
        ),
        "layout": "default",
        "items": [
            {
                "name": _t(
                    "Домашнее вино, белое / красное",
                    "Үй шарабы, ақ / қызыл",
                    "House Wine, White / Red",
                    "餐酒（白 / 红）",
                ),
                "desc": None,
                "price": "1980 ₸",
                "volume": _ml(150),
            }
        ],
    },
    {
        "title": _t("Шампанское", "Шампан", "Champagne", "香槟"),
        "layout": "default",
        "items": [
            {
                "name": _t(
                    "Moët & Chandon",
                    "Moët & Chandon",
                    "Moët & Chandon",
                    "Moët & Chandon",
                ),
                "desc": None,
                "price": "85000 ₸",
                "volume": _ml(750),
            }
        ],
    },
    {
        "title": _t(
            "Игристые вина",
            "Көбікті шараптар",
            "Sparkling Wines",
            "起泡酒",
        ),
        "layout": "default",
        "items": [
            {"name": _t("Lambrusco", "Lambrusco", "Lambrusco", "Lambrusco"), "desc": None, "price": "11000 ₸", "volume": _ml(750)},
            {"name": _t("Asti Martini", "Asti Martini", "Asti Martini", "Asti Martini"), "desc": None, "price": "18500 ₸", "volume": _ml(750)},
        ],
    },
    {
        "title": _t(
            "Белые вина",
            "Ақ шараптар",
            "White Wines",
            "白葡萄酒",
        ),
        "layout": "default",
        "items": [],
        "subsections": [
            {
                "title": _t("Франция", "Франция", "France", "法国"),
                "items": [
                    {"name": _t("Battle House Wine", "Battle House Wine", "Battle House Wine", "Battle House Wine"), "desc": None, "price": "9900 ₸", "volume": _ml(750)},
                    {"name": _t("Beau Mayne", "Beau Mayne", "Beau Mayne", "Beau Mayne"), "desc": None, "price": "16000 ₸", "volume": _ml(750)},
                    {"name": _t("Chablis", "Chablis", "Chablis", "Chablis"), "desc": None, "price": "32000 ₸", "volume": _ml(750)},
                ],
            },
            {
                "title": _t("Италия", "Италия", "Italy", "意大利"),
                "items": [
                    {"name": _t("Orvieto Classico", "Orvieto Classico", "Orvieto Classico", "Orvieto Classico"), "desc": None, "price": "16000 ₸", "volume": _ml(750)},
                    {"name": _t("Pinot Grigio", "Pinot Grigio", "Pinot Grigio", "Pinot Grigio"), "desc": None, "price": "16000 ₸", "volume": _ml(750)},
                    {"name": _t("Gavi DOCG Palas", "Gavi DOCG Palas", "Gavi DOCG Palas", "Gavi DOCG Palas"), "desc": None, "price": "22000 ₸", "volume": _ml(750)},
                ],
            },
            {
                "title": _t("Испания", "Испания", "Spain", "西班牙"),
                "items": [
                    {"name": _t("San Valentin", "San Valentin", "San Valentin", "San Valentin"), "desc": None, "price": "16000 ₸", "volume": _ml(750)},
                ],
            },
            {
                "title": _t("Чили", "Чили", "Chile", "智利"),
                "items": [
                    {"name": _t("Sauvignon Blanc", "Sauvignon Blanc", "Sauvignon Blanc", "Sauvignon Blanc"), "desc": None, "price": "6000 ₸", "volume": _ml(750)},
                ],
            },
        ],
    },
    {
        "title": _t(
            "Красные вина",
            "Қызыл шараптар",
            "Red Wines",
            "红葡萄酒",
        ),
        "layout": "default",
        "items": [],
        "subsections": [
            {
                "title": _t("Франция", "Франция", "France", "法国"),
                "items": [
                    {"name": _t("Battle House Wine", "Battle House Wine", "Battle House Wine", "Battle House Wine"), "desc": None, "price": "9900 ₸", "volume": _ml(750)},
                    {"name": _t("Beau Mayne", "Beau Mayne", "Beau Mayne", "Beau Mayne"), "desc": None, "price": "16000 ₸", "volume": _ml(750)},
                    {"name": _t("Chateau Pey La Tour", "Chateau Pey La Tour", "Chateau Pey La Tour", "Chateau Pey La Tour"), "desc": None, "price": "22000 ₸", "volume": _ml(750)},
                    {"name": _t("Chateau Teyssier", "Chateau Teyssier", "Chateau Teyssier", "Chateau Teyssier"), "desc": None, "price": "34000 ₸", "volume": _ml(750)},
                ],
            },
            {
                "title": _t("Италия", "Италия", "Italy", "意大利"),
                "items": [
                    {"name": _t("Chianti", "Chianti", "Chianti", "Chianti"), "desc": None, "price": "18000 ₸", "volume": _ml(750)},
                    {"name": _t("Bardolino", "Bardolino", "Bardolino", "Bardolino"), "desc": None, "price": "21000 ₸", "volume": _ml(750)},
                ],
            },
            {
                "title": _t("Испания", "Испания", "Spain", "西班牙"),
                "items": [
                    {"name": _t("San Valentin", "San Valentin", "San Valentin", "San Valentin"), "desc": None, "price": "16000 ₸", "volume": _ml(750)},
                ],
            },
            {
                "title": _t("Чили", "Чили", "Chile", "智利"),
                "items": [
                    {"name": _t("Merlot", "Merlot", "Merlot", "Merlot"), "desc": None, "price": "16000 ₸", "volume": _ml(750)},
                    {"name": _t("Cabernet Sauvignon", "Cabernet Sauvignon", "Cabernet Sauvignon", "Cabernet Sauvignon"), "desc": None, "price": "18000 ₸", "volume": _ml(750)},
                ],
            },
            {
                "title": _t("Казахстан", "Қазақстан", "Kazakhstan", "哈萨克斯坦"),
                "items": [
                    {"name": _t("Sary Arba Rkatsiteli", "Sary Arba Rkatsiteli", "Sary Arba Rkatsiteli", "Sary Arba Rkatsiteli"), "desc": None, "price": "13000 ₸", "volume": _ml(750)},
                    {"name": _t("Kyzylbastau", "Kyzylbastau", "Kyzylbastau", "Kyzylbastau"), "desc": None, "price": "13000 ₸", "volume": _ml(750)},
                    {"name": _t("Akbastau", "Akbastau", "Akbastau", "Akbastau"), "desc": None, "price": "15000 ₸", "volume": _ml(750)},
                    {"name": _t("Ak Arba Riesling", "Ak Arba Riesling", "Ak Arba Riesling", "Ak Arba Riesling"), "desc": None, "price": "15000 ₸", "volume": _ml(750)},
                    {"name": _t("Lagyl Arba Saperavi", "Lagyl Arba Saperavi", "Lagyl Arba Saperavi", "Lagyl Arba Saperavi"), "desc": None, "price": "15000 ₸", "volume": _ml(750)},
                    {"name": _t("Ainala Arba Gewurztraminer", "Ainala Arba Gewurztraminer", "Ainala Arba Gewurztraminer", "Ainala Arba Gewurztraminer"), "desc": None, "price": "18000 ₸", "volume": _ml(750)},
                ],
            },
        ],
    },
]
