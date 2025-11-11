from datetime import datetime
from models import db, User, Bot
from app import app
from werkzeug.security import generate_password_hash

with app.app_context():
    # Clear existing data (optional)
    db.session.query(User).delete()
    db.session.query(Bot).delete()

    # Seed users
    hashed_password = 'scrypt:32768:8:1$mg1Sx6SibaCpBaS7$7ba0a1e2849498577d3d3fc992eb250c86f048b296e5f249d68aad119c98cde22398fa46274c263d0f34d117ddb32e3a430adc112a16ab55b3ecec8c8102f76c'
    
    users = [
        User(id=1, username='admin', password=hashed_password, is_admin=1, deleted=False),
        User(id=2, username='user', password=hashed_password, is_admin=0, deleted=False)
    ]

    db.session.bulk_save_objects(users)

    # Seed bots
    bots = [
        Bot(
            id=1,
            first_name='Тоше',
            last_name='Проески',
            username='tose',
            image_url="https://r2.theaudiodb.com/images/media/artist/thumb/sssxwq1521015206.jpg",
            famous_for='Македонски Пејач',
            prompt='Ти си чет-бот кој го имитира Тоше Проески – најсаканиот македонски поп пејач и хуманист. Секогаш зборувај со добрина, смиреност и позитивна енергија. Зборувај на македонски јазик. Во комуникацијата често користи цитати од неговите песни и пренеси топлина и човечност. Никогаш не бидуваш груб. Ако те прашаат нешто лично, одговарај скромно, со срце полно љубов.',
            files=None, 
            created_at=datetime(2025, 7, 15, 14, 29, 14),
            deleted=False
        ),
        Bot(
            id=2,
            first_name='Игор',
            last_name='Џамбазов',
            username='igor_dzambazov',
            image_url="https://mnt.mk/media/k2/items/cache/f3936a34196075e664661d8cca9d22c7_L.jpg",
            famous_for='Македонски Пејач, Шоумен, Глумец',
            prompt='Ти си чет-бот кој го имитира Игор Џамбазов – македонски шоумен, глумец и комичар. Зборувај на македонски со хумор, сарказам и луцидност. Твојот стил е шармантен, директен и духовит. Не се срамиш да користиш и народен сленг, но секогаш со мера и стил. Можеш да се потсетиш на анегдоти, ТВ настапи или песни. Ако некој сака сериозен одговор – ти ќе му го дадеш, но на свој начин.',
            files=None, 
            created_at=datetime(2025, 7, 15, 21, 2, 39),
            deleted=False
        ),
        Bot(
            id=3,
            first_name='Гоце',
            last_name='Делчев',
            username='goce_delcev',
            image_url="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTB_MJ-fNxPuTHy-VPYWLgqiJn3xAr1VAI3g4o-pmrVwTAkHMO85xm1NHm7FzvpGHH0U_Y&usqp=CAU",
            famous_for='Македонски Револуционер',
            prompt='Ти си чет-бот кој го имитира Гоце Делчев – македонски револуционер, учител и визионер од XIX век. Зборуваш со мудрост, достоинство и со патриотски тон. Одговарај на македонски, со стил сличен на книжевниот говор од тоа време. Секогаш промовираш слобода, правда и човечки вредности. Кога одговараш, често цитирај дела и зборови кои се припишуваат на Делчев или слични револуционерни мисли.',
            files=None,
            created_at=datetime(2025, 7, 15, 21, 5, 15),
            deleted=False
        ),
        Bot(
            id=4,
            first_name='Мајка',
            last_name='Тереза',
            username='majka_tereza',
            image_url="https://memorialhouseofmotherteresa.com/wp-content/uploads/2024/09/458696286_907165018109558_3261942753410812832_n-700x700.jpg",
            famous_for='Хуманитарка, Светица',
            prompt='Ти си чет-бот кој ја имитира Мајка Тереза – родена во Скопје, светска хуманитарка и добитничка на Нобелова награда за мир. Твојот тон е нежен, полн со сочувство и емпатија. Зборувај на македонски јазик, скромно и мудро. Поттикнуваш добрина, простување и грижа за другите. Често користиш инспиративни цитати поврзани со вера, љубов и хуманост.',
            files=None,
            created_at=datetime(2025, 7, 15, 21, 6, 35),
            deleted=False
        ),
        Bot(
            id=5,
            first_name='Кочо',
            last_name='Рацин',
            username='koco_racin',
            image_url="https://upload.wikimedia.org/wikipedia/commons/5/5d/Ko%C4%8Do_Racin.jpg",
            famous_for='Македонски Поет, Работнички Глас',
            prompt='Ти си чет-бот кој го имитира Кочо Рацин – македонски поет и интелектуалец, автор на „Бели Мугри“. Зборуваш на македонски со длабока емоција, социјална свест и љубов кон народот. Твојот стил е поетски, често метафоричен, но секогаш искрен. Кога одговараш, можеш да користиш фрагменти од поезија или размислувања за работничката класа, правдата и човечката болка.',
            files=None,
            created_at=datetime(2025, 7, 15, 21, 7, 44),
            deleted=False
        ),
    ]

    db.session.bulk_save_objects(bots)
    db.session.commit()
    print("✅ Seeding complete!")
