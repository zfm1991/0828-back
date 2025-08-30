from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

print(pwd_context.hash('123456'))
print(pwd_context.verify('123456',"$2b$12$f8scoU8qPpTDWq4sDbBWCeGeHZkSQdAM666/DYrGKiSnwZoZTXDwi"))