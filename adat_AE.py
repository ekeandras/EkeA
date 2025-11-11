from dataclasses import dataclass

@dataclass
class GyakorlatAE:
    nev: str
    izom: str
    tipus: str
    szint: str
    ismetles: str

GYAKORLATOK_AE = [
    GyakorlatAE("Fekvenyomás rúddal", "chest", "gym", "beginner", "3x8-12"),
    GyakorlatAE("Fekvőtámasz", "chest", "bodyweight", "beginner", "3x10-15"),
    GyakorlatAE("Fekvenyomás döntött padon", "chest", "gym", "intermediate", "4x8-10"),
    GyakorlatAE("Fekvőtámasz lábemeléssel", "chest", "bodyweight", "intermediate", "4x12-15"),
    GyakorlatAE("Lehúzás mellhez", "back", "gym", "beginner", "3x8-12"),
    GyakorlatAE("Evezés rúddal", "back", "gym", "intermediate", "4x6-10"),
    GyakorlatAE("Húzódzkodás", "back", "bodyweight", "intermediate", "4x max"),
    GyakorlatAE("Guggolás rúddal", "legs", "gym", "beginner", "3x8-10"),
    GyakorlatAE("Kitörés", "legs", "gym", "intermediate", "3x10-12"),
    GyakorlatAE("Saját testsúlyos guggolás", "legs", "bodyweight", "beginner", "3x15-20"),
    GyakorlatAE("Vállból nyomás kézisúllyal", "shoulders", "gym", "beginner", "3x8-12"),
    GyakorlatAE("Oldalemelés", "shoulders", "gym", "beginner", "3x12-15"),
    GyakorlatAE("Pike push-up", "shoulders", "bodyweight", "intermediate", "4x8-12"),
    GyakorlatAE("Bicepsz állva rúddal", "arms", "gym", "beginner", "3x8-12"),
    GyakorlatAE("Csigás letolás tricepszre", "arms", "gym", "beginner", "3x10-12"),
    GyakorlatAE("Szűk fekvőtámasz", "arms", "bodyweight", "beginner", "3x10-15"),
    GyakorlatAE("Plank", "core", "bodyweight", "beginner", "3x30 mp"),
    GyakorlatAE("Orosz twist", "core", "bodyweight", "beginner", "3x20"),
    GyakorlatAE("Lábemelés függésben", "core", "gym", "intermediate", "4x10-15"),
]
