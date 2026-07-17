# Protocol App

Este projeto contém um script Python que consulta nomes de serviço para portas TCP/UDP.

## Requisitos

- Python 3.11
- Docker

## Executar localmente

```bash
cd /path/to/venv
python app.py
```

## Construir a imagem Docker

```bash
docker build -t protocol .
```

## Executar o container

```bash
docker run --rm protocol
```

## Executar de forma interativa

```bash
docker run --rm -it --entrypoint /bin/sh protocol
```
