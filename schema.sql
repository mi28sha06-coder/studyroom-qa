-- Проект схемы PostgreSQL; выполнение и интеграция с приложением не заявляются.
CREATE EXTENSION IF NOT EXISTS btree_gist;
CREATE TABLE app_user (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, login text UNIQUE NOT NULL);
CREATE TABLE room (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, name text UNIQUE NOT NULL, capacity integer NOT NULL CHECK (capacity > 0));
CREATE TABLE booking (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id bigint NOT NULL REFERENCES app_user(id),
    room_id bigint NOT NULL REFERENCES room(id),
    starts_at timestamp NOT NULL,
    ends_at timestamp NOT NULL,
    cancelled boolean NOT NULL DEFAULT false,
    CHECK (ends_at - starts_at BETWEEN interval '1 hour' AND interval '4 hours'),
    CHECK (starts_at::date = ends_at::date),
    CHECK (starts_at::time >= time '09:00' AND ends_at::time <= time '21:00'),
    EXCLUDE USING gist (room_id WITH =, tsrange(starts_at, ends_at, '[)') WITH &&) WHERE (NOT cancelled)
);
-- Время — локальное время одной учебной площадки; для разных зон нужна отдельная модель.
