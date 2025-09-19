from django.contrib.auth.models import BaseUserManager

class CustomUserManager(BaseUserManager):
    def create_user(self, email, password, nome, cpf, numero, rua, bairro, cidade, estado, **extra_fields):
        if None in (email, password, nome, cpf, numero, rua, bairro, cidade, estado):
            raise ValueError('Faltando um ou mais campos obrigatórios.')
        
        extra_fields.setdefault('is_active',True)
        user = self.model(email=self.normalize_email(email),
                          nome=nome,
                          cpf=cpf,
                          numero=numero,
                          rua=rua,
                          bairro=bairro,
                          cidade=cidade,
                          estado=estado)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password, nome, cpf, numero, rua, bairro, cidade, estado, **extra_fields):
        
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        return self.create_user(email, password, nome, cpf, numero, rua, bairro, cidade, estado, **extra_fields)