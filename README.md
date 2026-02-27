# 🔐 Gestor de Contraseñas Cifrado / Encrypted Password Manager

> A secure password manager with AES encryption (Fernet) and SHA-256 master key | Gestor de contraseñas con cifrado AES (Fernet) y llave maestra SHA-256

---

## 🇪🇸 Español

### 📋 Descripción
Gestor de contraseñas de consola desarrollado en Python. Combina dos métodos de seguridad, SHA-256 para proteger el acceso con contraseña maestra y cifrado AES (Fernet) para almacenar las credenciales de forma que puedan ser recuperadas. Organiza las credenciales en bóvedas por categoría y permite descifrar passwords bajo demanda.

### ⚙️ Tecnologías usadas
- **Python 3**
- **hashlib** — SHA-256 para la contraseña maestra
- **cryptography (Fernet)** — cifrado AES para las passwords guardadas
- **JSON** — como base de datos local

### 🚀 Cómo instalarlo y usarlo

**1. Cloná el repositorio:**
```bash
git clone https://github.com/luninpotrer-png/gestor-cifrado.git
cd gestor-cifrado
```

**2. Instalá la dependencia:**
```bash
pip install cryptography
```

**3. Ejecutá el programa:**
```bash
python main.py
```

**4. Primera vez:**
- El programa pedirá crear una contraseña maestra
- Se generará automáticamente una clave de cifrado

**5. Menú principal:**
```
1. Ver bóvedas
2. Agregar credencial
3. Buscar credencial + ver password descifrada
4. Salir
```

**6. Bóvedas disponibles:**
- 🌐 Redes Sociales
- 💼 Trabajo
- 🏦 Bancos

### 🔒 Seguridad
| Elemento | Método |
|----------|--------|
| Contraseña maestra | SHA-256 (irreversible) |
| Passwords guardadas | Fernet AES (reversible) |
| Clave de cifrado | Guardada en `clave.json` (local) |

### 👨‍💻 Sobre el autor
Soy Owen, estudiante de Ingeniería Informática en Perú, autodidacta apasionado por la programación y la ciberseguridad. Este es mi tercer proyecto personal enfocado en seguridad, combinando conceptos de cifrado simétrico y hashing. Actualmente entrenando en TryHackMe con enfoque en análisis forense y seguridad defensiva.

---

## 🇬🇧 English

### 📋 Description
A console-based password manager built in Python. Combines two security methods, SHA-256 to protect access with a master password and AES encryption (Fernet) to store credentials in a recoverable way. Organizes credentials in category-based vaults and allows decrypting passwords on demand.

### ⚙️ Technologies used
- **Python 3**
- **hashlib** — SHA-256 for the master password
- **cryptography (Fernet)** — AES encryption for stored passwords
- **JSON** — as local database

### 🚀 How to install and use

**1. Clone the repository:**
```bash
git clone https://github.com/luninpotrer-png/gestor-cifrado.git
cd gestor-cifrado
```

**2. Install the dependency:**
```bash
pip install cryptography
```

**3. Run the program:**
```bash
python main.py
```

**4. First time:**
- The program will ask you to create a master password
- An encryption key will be automatically generated

**5. Main menu:**
```
1. View vaults
2. Add credential
3. Search credential + view decrypted password
4. Exit
```

**6. Available vaults:**
- 🌐 Social Media
- 💼 Work
- 🏦 Banks

### 🔒 Security
| Element | Method |
|---------|--------|
| Master password | SHA-256 (irreversible) |
| Stored passwords | Fernet AES (reversible) |
| Encryption key | Stored in `clave.json` (local) |

### 👨‍💻 About the author
I'm Owen, a Computer Engineering student from Peru, self-taught and passionate about programming and cybersecurity. This is my third personal project focused on security, combining symmetric encryption and hashing concepts. Currently training on TryHackMe with a focus on digital forensics and defensive security.

---

> ⭐ Si te gustó el proyecto no olvides dejar una estrella / If you liked the project don't forget to leave a star!