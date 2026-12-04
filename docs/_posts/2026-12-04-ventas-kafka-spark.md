---
layout: post
title: "ventas-kafka-spark: a sale across five microservices over Kafka, with analytics in Spark"
description: "Sales, inventory, order, payment and delivery talk only through Kafka topics; payment adds 16% VAT per line and Apache Spark summarizes the payments by product."
tags: [Java, Spring Boot, Kafka, Spark, Microservices, Docker]
new: true
links:
  - url: "https://github.com/josesaid/ventas-kafka-spark"
    label: "Source on GitHub"
  - url: "https://josesaid.github.io/ventas-kafka-spark/"
    label: "Project page"
  - url: "https://josesaid.github.io/ventas-kafka-spark/diagramas/english/workflow-english.html"
    label: "Sequence diagrams (English)"
  - url: "https://josesaid.github.io/ventas-kafka-spark/diagramas/espa%C3%B1ol/flujo-espa%C3%B1ol.html"
    label: "Diagramas de secuencia (español)"
  - url: "https://dev.to/said_olano/one-sale-five-microservices-zero-rest-calls-kafka-spark-in-java-21-4l6b"
    label: "Article on dev.to"
---

ventas-kafka-spark simulates one sale from start to finish. Five "microservices" (sales, inventory, order, payment and delivery) are independent classes in a single Spring Boot app, and they only talk through Kafka: each one consumes a topic and publishes the next (`sale.created` → `inventory.reserved` → `order.created` → `payment.processed` → `delivery.scheduled`).

The sample purchase is 2 t-shirts at $50 and one pair of Levi's 502 jeans at $600. Inventory reserves every line or none, payment adds 16% VAT per line ($700.00 + $112.00 = $812.00), and a monitor closes the flow when delivery is scheduled. Afterwards a separate Apache Spark container reads `payment.processed` from the beginning with Structured Streaming (`AvailableNow`) and prints units, subtotal, VAT and total by product.

The full walkthrough is in the dev.to article [One Sale, Five Microservices, Zero REST Calls: Kafka + Spark in Java 21](https://dev.to/said_olano/one-sale-five-microservices-zero-rest-calls-kafka-spark-in-java-21-4l6b).

The sequence diagrams ([English](https://josesaid.github.io/ventas-kafka-spark/diagramas/english/workflow-english.html), [español](https://josesaid.github.io/ventas-kafka-spark/diagramas/espa%C3%B1ol/flujo-espa%C3%B1ol.html)) cover four scenarios:

| Scenario | English | Español |
|---|---|---|
| A. Successful sale | [Sequence diagram](https://josesaid.github.io/ventas-kafka-spark/diagramas/english/scenario-a-successful-sale.html) | [Diagrama de secuencia](https://josesaid.github.io/ventas-kafka-spark/diagramas/espa%C3%B1ol/escenario-a-venta-exitosa.html) |
| B. Out of stock | [Sequence diagram](https://josesaid.github.io/ventas-kafka-spark/diagramas/english/scenario-b-out-of-stock.html) | [Diagrama de secuencia](https://josesaid.github.io/ventas-kafka-spark/diagramas/espa%C3%B1ol/escenario-b-sin-stock.html) |
| C. Spark analytics | [Sequence diagram](https://josesaid.github.io/ventas-kafka-spark/diagramas/english/scenario-c-spark-analytics.html) | [Diagrama de secuencia](https://josesaid.github.io/ventas-kafka-spark/diagramas/espa%C3%B1ol/escenario-c-analitica-spark.html) |
| D. Startup with start.sh | [Sequence diagram](https://josesaid.github.io/ventas-kafka-spark/diagramas/english/scenario-d-start-sh-startup.html) | [Diagrama de secuencia](https://josesaid.github.io/ventas-kafka-spark/diagramas/espa%C3%B1ol/escenario-d-arranque-start-sh.html) |

**Stack:** Java 21, Spring Boot 3.4.1 with spring-kafka, Apache Kafka 3.8 (KRaft), Apache Spark 4.0, Maven, Docker Compose. Run it with `./start.sh`; details are in the [README](https://github.com/josesaid/ventas-kafka-spark#readme).
