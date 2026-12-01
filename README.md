# Kafka-With-Python 
Kafka-With-Python/
│
├── docker-compose.yml
├── .env
├── .env.example
├── .gitignore
├── README.md
│
├── docs/
│   ├── learning-roadmap.md
│   ├── learning-context.md
│   ├── kafka-notes.md
│   ├── architecture.md
│   ├── docker-setup.md
│   │
│   └── sessions/
│       ├── session-01.md
│       ├── session-02.md
│       └── session-03.md
│
├── kafka-playground/
│   │
│   ├── topics/
│   │   └── README.md
│   │
│   ├── producers/
│   │   └── README.md
│   │
│   ├── consumers/
│   │   └── README.md
│   │
│   ├── consumer-groups/
│   │   └── README.md
│   │
│   ├── partitions/
│   │   └── README.md
│   │
│   ├── replication/
│   │   └── README.md
│   │
│   └── failure-testing/
│       └── README.md
│
├── app/
│   │
│   ├── api/
│   │   ├── main.py
│   │   ├── routes/
│   │   │   ├── products.py
│   │   │   └── orders.py
│   │   └── schemas/
│   │       ├── product.py
│   │       └── order.py
│   │
│   ├── kafka/
│   │   ├── producer.py
│   │   ├── consumer.py
│   │   ├── topics.py
│   │   └── config.py
│   │
│   ├── consumers/
│   │   ├── order_consumer.py
│   │   ├── inventory_consumer.py
│   │   ├── notification_consumer.py
│   │   └── analytics_consumer.py
│   │
│   ├── database/
│   │   ├── connection.py
│   │   ├── models.py
│   │   └── repositories/
│   │
│   └── core/
│       ├── config.py
│       └── logging.py
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── e2e/
│
└── requirements.txt