FROM python:3.12-slim
WORKDIR /work
COPY . /work
RUN pip install -e ".[dev]"
CMD ["python", "-m", "pytest", "-q"]
