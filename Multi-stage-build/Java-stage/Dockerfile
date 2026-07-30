########################################
# ---------- Build Stage ----------
########################################

FROM ubuntu:24.04 AS build

WORKDIR /calculator

RUN apt-get update && \
    apt-get install -y openjdk-21-jdk

COPY . .

RUN javac Calculator.java


############################################
# ---------- Runtime Stage ----------
#############################################

FROM gcr.io/distroless/java21-debian12

WORKDIR /calculator

COPY --from=build /calculator/Calculator.class .

ENTRYPOINT ["java","Calculator"]


# This gives you:

# Ubuntu for compiling.
# Distroless for running.