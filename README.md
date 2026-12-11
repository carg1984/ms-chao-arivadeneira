PROYECTO FINAL DE KUBERNETES Y OPENSHIFT

1. OBJETIVO
Documentar la implementación propuesta del microservicio ms-chao, encargado de responder a solicitudes HTTP internas y ofrecer un endpoint de verificación de salud.

2. DESCRIPCIÓN FUNCIONAL
- GET /chao: devuelve el texto "chao".
- GET /live: devuelve el texto "ok".
- Puerto interno del contenedor: 8000.
- ms-chao es consumido por ms-hola mediante el Service interno http://ms-chao:8000.
- No se publica mediante una Route externa.

3. TECNOLOGÍAS
Python, Docker, Kubernetes, OpenShift, GitHub, GitHub Actions y Docker Hub.

4. ESTRUCTURA DEL REPOSITORIO
.
├── main.py
├── Dockerfile
├── README.md
├── .github/
│   └── workflows/
│       └── docker-build.yml
└── k8s/
    ├── configmap.yaml
    ├── deployment.yaml
    ├── hpa.yaml
    └── service.yaml


5. DESCRIPCIÓN DE LOS MANIFIESTOS
5.1 configmap.yaml: ConfigMap ms-chao-config con APP_PORT="8000". El código Python debe leer esta variable para utilizarla.

5.2 deployment.yaml: Deployment ms-chao, una réplica inicial, imagen TU_USUARIO_DOCKERHUB/ms-chao:latest, puerto 8000 y envFrom desde ms-chao-config. Requests: CPU 50m y memoria 64Mi. Límites: CPU 200m y memoria 128Mi. Readiness y liveness HTTP en /live.

5.3 service.yaml: Service ms-chao de tipo ClusterIP, puerto 8000 y targetPort 8000, selector app=ms-chao.

5.4 hpa.yaml: HPA ms-chao-hpa con autoscaling/v2, entre 1 y 3 réplicas, objetivo de CPU del 70 % respecto al request. Requiere métricas de CPU del clúster.

5.5 ci-cd.yml: workflow activado por push a main y opcionalmente workflow_dispatch. Construye la imagen, la publica en Docker Hub con etiqueta SHA y latest, y despliega en OpenShift mediante oc.

6. PROCEDIMIENTO DE USO E IMPLEMENTACIÓN
1) Crear el repositorio ms-chao y sus archivos.
2) Implementar main.py y Dockerfile; verificar compatibilidad con UID arbitrario de OpenShift.
3) Construir y probar localmente la imagen.
4) Publicar la imagen en Docker Hub y actualizar el nombre de imagen en deployment.yaml.
5) Configurar acceso a OpenShift y seleccionar el namespace.
6) Aplicar los manifiestos YAML.
7) Configurar los secretos de GitHub Actions y activar el pipeline.
8) Comprobar los endpoints, los pods y el rollout.

7. CONFIGURACIÓN DE GITHUB ACTIONS
Variable: DOCKERHUB_USERNAME.
Secretos: DOCKERHUB_PAT, OPENSHIFT_SERVER, OPENSHIFT_TOKEN y OPENSHIFT_NAMESPACE.
El runner debe tener conectividad con la API de OpenShift. Nunca almacenar credenciales en el repositorio.

AUTOR
Carlos Rivadeneira - Proyecto Final
