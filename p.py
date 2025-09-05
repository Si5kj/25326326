import random
import file_operations
from faker import Faker


abilites = ["Стремительный прыжок", "Электрический выстрел", "Ледяной удар", "Стремительный удар", "Кислотный взгляд", "Тайный побег", "Ледяной выстрел", "Огненный заряд"]
fake = Faker("ru_RU")

charsheet = {
  "first_name": fake.name(),
  "last_name": "",
  "job": fake.job(),
  "town": fake.city(),

  "strength": random.randint(3,18),
  "agility": random.randint(3,18),
  "endurance": random.randint(3,18),
  "intelligence": random.randint(3,18),
  "luck": random.randint(3,18),

  "skill_1": random.choice(abilites),
  "skill_2": random.choice(abilites),
  "skill_3": random.choice(abilites)
}


file_operations.render_template("charsheet.svg", "result.svg", charsheet)



print(fake.name())