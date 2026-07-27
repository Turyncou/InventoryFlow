FROM maven:3.9.11-eclipse-temurin-17 AS build

WORKDIR /workspace
COPY app/pom.xml app/pom.xml
COPY deploy/maven-settings.xml /tmp/maven-settings.xml
RUN mvn -s /tmp/maven-settings.xml -f app/pom.xml -B dependency:go-offline
COPY app/src app/src
RUN mvn -s /tmp/maven-settings.xml -f app/pom.xml -B -DskipTests package

FROM eclipse-temurin:17-jre-jammy

RUN apt-get update \
    && apt-get install --no-install-recommends -y curl \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --system --uid 10001 --create-home inventoryflow

WORKDIR /opt/inventoryflow
COPY --from=build /workspace/app/target/inventoryflow-*.jar app.jar
RUN chown -R inventoryflow:inventoryflow /opt/inventoryflow
USER inventoryflow

EXPOSE 18080
ENTRYPOINT ["java", "-XX:MaxRAMPercentage=75", "-jar", "app.jar"]
