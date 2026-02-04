import zipfile
import shutil

# Créer un dossier temporaire
shutil.rmtree('/mnt/data/tradebrainrotsfr', ignore_errors=True)
os.mkdir('/mnt/data/tradebrainrotsfr')

# Ajouter index.html
index_html_content = '''<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <title>tradebrainrotsfr</title>
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <style>
    body { margin:0; font-family:Arial; text-align:center; background:#0f2027; color:white; }
    header { padding:15px; background:rgba(0,0,0,0.5); font-size:22px; font-weight:bold; }
    .container { padding:15px; padding-bottom:80px; }
    .card { background:rgba(255,255,255,0.1); border-radius:15px; padding:20px; margin:12px 0; }
    input { padding:10px; border-radius:8px; border:none; width:80%; margin:5px 0; }
    button { padding:10px 18px; border:none; border-radius:10px; background:#00ffcc; font-size:15px; cursor:pointer; margin:5px; }
    nav { position:fixed; bottom:0; width:100%; background:rgba(0,0,0,0.6); display:flex; justify-content:space-around; padding:8px 0; }
    nav button { background:none; color:white; font-size:14px; }
  </style>
</head>
<body>
<header>🧠 tradebrainrotsfr</header>
<div class="container">
  <div id="login" class="card">
    <h2>Connexion</h2>
    <input id="loginName" placeholder="Pseudo">
    <br>
    <button onclick="login()">Se connecter</button>
    <p>Pas encore inscrit ?</p>
    <button onclick="show('register')">Créer un compte</button>
  </div>
  <div id="register" class="card" style="display:none;">
    <h2>Inscription</h2>
    <input id="registerName" placeholder="Choisis un pseudo">
    <br>
    <button onclick="register()">Créer mon compte</button>
    <br><br>
    <button onclick="show('login')">Retour</button>
  </div>
  <div id="home" class="card" style="display:none;">
    <h2>Bienvenue <span id="user"></span> 👋</h2>
    <p>Trade et achat sécurisé de Brainrots Fortnite</p>
    <button onclick="logout()">Déconnexion</button>
  </div>
</div>
<script>
let user = localStorage.getItem("user");
if(user){ showHome(); }
function show(id){ document.querySelectorAll('.card').forEach(c=>c.style.display="none"); document.getElementById(id).style.display="block"; }
function register(){ let name=document.getElementById("registerName").value; if(name.length<3){alert("Pseudo trop court"); return;} localStorage.setItem("user",name); showHome(); }
function login(){ let name=document.getElementById("loginName").value; if(name.length<3){alert("Pseudo invalide"); return;} localStorage.setItem("user",name); showHome(); }
function showHome(){ document.getElementById("user").innerText=localStorage.getItem("user"); show("home"); }
function logout(){ localStorage.removeItem("user"); show("login"); }
</script>
</body>
</html>'''

with open('/mnt/data/tradebrainrotsfr/index.html','w',encoding='utf-8') as f:
    f.write(index_html_content)

# Copier le logo dans le dossier
shutil.copy('/mnt/data/A_logo_for_"tradebrainrotsfr,"_a_Fortnite_trading_.png','/mnt/data/tradebrainrotsfr/logo.png')

# Créer un zip
zipf = zipfile.ZipFile('/mnt/data/tradebrainrotsfr_site.zip', 'w', zipfile.ZIP_DEFLATED)
for root, dirs, files in os.walk('/mnt/data/tradebrainrotsfr'):
    for file in files:
        zipf.write(os.path.join(root, file), arcname=file)
zipf.close()
