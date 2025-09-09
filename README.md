# Visualizador 3D com Open3D

Este projeto carrega uma malha 3D (`.obj`) e exibe na janela interativa usando **Open3D**.

---

## 1️⃣ Pré-requisitos
- Windows 10/11
- GPU NVIDIA (GTX/RTX) com drivers atualizados
- Python 3.10 ou 3.11

---

## 2️⃣ Instalação
```powershell
# Criar ambiente virtual
python -m venv venv
.\venv\Scripts\activate

# Atualizar pip
python -m pip install --upgrade pip

# Instalar dependências
pip install open3d PyOpenGL glfw numpy
```
---

## 3️⃣ Estrutura
```3d_viewer/
│
├── main.py
├── check_opengl.py
├── mesh_loader.py
├── point_generator.py
├── visualizer.py
│
├── models/
│   └── car.obj

```

---

## 4️⃣ Testar OpenGL
```
python check_opengl.py
```

---

## 5️⃣ Rodar o visualizador
```
python main.py
```
---

## 6️⃣ Possíveis erros
    - GLFW Error: The driver does not appear to support OpenGL
    - → Configurar Python para rodar com GPU dedicada NVIDIA no painel de controle.

    - Malha não tem faces triangulares
    - → Reexporte o modelo no Blender/FreeCAD marcando Triangulate Faces.

---