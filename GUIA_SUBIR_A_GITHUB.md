# Guía para subir este proyecto a GitHub

Esta guía asume que ya tienes una cuenta de GitHub y Git instalado en tu computador.

## 1. Crear el repositorio en GitHub

1. Entra a GitHub.
2. Presiona **New repository**.
3. Ponle un nombre, por ejemplo: `metaheuristics` o `metaheuristicas-optimizacion`.
4. Puedes elegir público o privado.
5. Si vas a subir esta carpeta desde tu computador, crea el repositorio vacío: sin README, sin `.gitignore` y sin licencia. Esta carpeta ya trae esos archivos.

## 2. Abrir terminal en la carpeta del proyecto

Entra a la carpeta donde están estos archivos:

```bash
cd ruta/a/metaheuristics_course_github_ready
```

## 3. Inicializar Git

```bash
git init
git branch -M main
git status
```

## 4. Agregar archivos y crear el primer commit

```bash
git add .
git commit -m "Primer commit: notebooks de metaheuristicas"
```

## 5. Conectar con GitHub

Copia la URL del repositorio que creaste. Debe verse parecido a esto:

```bash
https://github.com/TU_USUARIO/NOMBRE_DEL_REPO.git
```

Luego ejecuta:

```bash
git remote add origin https://github.com/TU_USUARIO/NOMBRE_DEL_REPO.git
git remote -v
```

## 6. Subir a GitHub

```bash
git push -u origin main
```

Después de eso, recarga la página del repositorio en GitHub y deberían aparecer los notebooks, el README, el `.gitignore`, el `requirements.txt` y el `common.py`.

## 7. Flujo normal para futuras actualizaciones

Cada vez que edites un notebook:

```bash
git status
git add .
git commit -m "Describe brevemente el cambio"
git push
```

Ejemplos de mensajes de commit:

```bash
git commit -m "Agrega explicación de sensibilidad en Tabu Search"
git commit -m "Corrige ejemplo de Simulated Annealing"
git commit -m "Ordena notebooks y actualiza README"
```

## 8. Recomendaciones antes de entregar o mostrar

- Ejecuta cada notebook desde arriba hacia abajo para revisar que no tenga errores.
- Borra outputs muy pesados si hay gráficos o resultados enormes.
- Verifica que el README explique claramente qué contiene el repositorio.
- No subas la carpeta `.venv`; para eso está el `.gitignore`.
- No subas archivos temporales ni checkpoints de Jupyter.

Para limpiar outputs de notebooks desde terminal puedes usar:

```bash
jupyter nbconvert --clear-output --inplace *.ipynb
```

## 9. Problemas típicos

### Error: `remote origin already exists`

Significa que la carpeta ya tenía un remoto configurado. Puedes revisar con:

```bash
git remote -v
```

Y cambiarlo con:

```bash
git remote set-url origin https://github.com/TU_USUARIO/NOMBRE_DEL_REPO.git
```

### GitHub pide usuario/token

GitHub ya no suele aceptar contraseña normal desde terminal para HTTPS. Puedes usar GitHub Desktop, GitHub CLI o configurar un token personal desde GitHub.

### No aparece el README bonito

Debe llamarse exactamente:

```text
README.md
```

Y debe estar en la raíz del repositorio, no dentro de otra carpeta.
