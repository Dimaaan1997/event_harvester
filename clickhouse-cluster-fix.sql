
                     ┌──────────────────────────────────┐
                     │          ZooKeeper               │
                     │  Хранит метаданные ReplicatedMT  │
                     │  - очередь операций              │
                     │  - список реплик                 │
                     │  - last_part, mutations и т.д.   │
                     └──────────────────────────────────┘
                                   ▲
                                   │
                ┌──────────────────┼───────────────────┐
                │                  │                   │
                │                  │                   │
      ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
      │  ClickHouse 1   │  │  ClickHouse 2   │  │  ClickHouse 3   │
      │  replica_1      │  │  replica_2      │  │  replica_3      │
      │                 │  │                 │  │                 │
      │ shard.test      │  │ shard.test      │  │ shard.test      │
      │ ReplicatedMT    │  │ ReplicatedMT    │  │ ReplicatedMT    │
      └─────────────────┘  └─────────────────┘  └─────────────────┘
                │                  │                   │
                └─────────── данные синхронизируются ──┘

--Создание 1 шарда кликхауса с одной репликой

--путь до ZooKeeper 1 для первого шарда: /clickhouse/tables/shard1/test

CREATE DATABASE shard;

CREATE TABLE shard.test (id Int64, event_time DateTime)
Engine=ReplicatedMergeTree('/clickhouse/tables/shard1/test', 'replica_1')
PARTITION BY toYYYYMMDD(event_time) ORDER BY id;

CREATE TABLE default.test (id Int64, event_time DateTime)
ENGINE = Distributed('company_cluster', 'shard', test, rand());


CREATE DATABASE replica;

CREATE TABLE replica.test (id Int64, event_time DateTime)
Engine=ReplicatedMergeTree('/clickhouse/tables/shard1/test', 'replica_2')
PARTITION BY toYYYYMMDD(event_time) ORDER BY id;


ALTER TABLE shard.user_events
ADD COLUMN event_time_insert DateTime64(3, 'UTC') DEFAULT now64(3, 'UTC');