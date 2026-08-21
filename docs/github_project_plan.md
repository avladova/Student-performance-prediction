# План упорядочения GitHub Project: LMS dashboard

## Целевая организация

На скриншоте доски уже есть удачный поток **Backlog → Ready → In progress → In review** и представления `Current iteration`, `Next iteration`, `Prioritized backlog`, `Roadmap`, `In review`, `My items`. Его следует сохранить: он соответствует исследовательскому циклу и не требует создания параллельных статусов. Для закрытия работ нужен пятый статус **Done**, который не должен отображаться в активной текущей итерации, но необходим в общем списке и дорожной карте.

| Поле Project | Тип / значения | Назначение |
| --- | --- | --- |
| `Status` | Backlog, Ready, In progress, In review, Done | Единый рабочий поток |
| `Priority` | P0, P1, P2 | Очередность, не равная срочности уведомлений |
| `Iteration` | Current, Next, Future | Планирование коротких исследовательских циклов |
| `Estimate` | 1, 2, 3, 5 | Относительная трудоёмкость |
| `Area` | Data, Methods, Modelling, Intervention, Repository | Отображение тематической зависимости |
| `Deliverable` | Dataset, Dictionary, Notebook, Report, Pull request | Проверяемый выход задачи |
| `Data period` | 2022/23, 2023/24, 2024/25, Cross-year | Явная временная граница |
| `Evidence / link` | URL | Ссылка на PR, документ, отчёт или выпуск данных |

> **Правило доски:** в `In progress` одновременно находится не более трёх карточек, а в `In review` — не более пяти. Любая карточка с моделью должна иметь ссылку на описание данных, схему валидации и интерпретацию действия при риск-сигнале.

## Карточки для начальной загрузки

| № | Название карточки | Area | Priority | Estimate | Iteration | Стартовый статус | Критерий готовности |
| ---: | --- | --- | --- | ---: | --- | --- | --- |
| 1 | **Review repository-restructuring pull request** | Repository | P0 | 1 | Current | In review | Ветка `chore/research-repository-restructure-20260821` проверена, замечания закрыты, PR готов к слиянию. |
| 2 | **Create versioned LMS activity and topic dictionaries** | Data | P0 | 3 | Current | Ready | Для каждого варианта названия есть нормализованный код, тип работы, тема, версия и журнал исключений. |
| 3 | **Define the analytical data contract and source manifest** | Data | P0 | 2 | Current | Ready | Описаны единица наблюдения, правило попыток, пропуски, источники, SHA и период. |
| 4 | **Build a normalised long-format LMS dataset** | Data | P1 | 5 | Next | Backlog | Преобразование воспроизводимо; происхождение и словарь сохранены для каждой записи. |
| 5 | **Profile data quality by course, cohort and academic year** | Methods | P1 | 3 | Next | Backlog | Есть отчёт о полноте, повторах, максимумах шкал и структурных расхождениях. |
| 6 | **Establish temporal baselines for early-risk prediction** | Modelling | P1 | 5 | Future | Backlog | Сравнены baseline и нелинейная модель на временном holdout; зафиксированы калибровка и ошибки. |
| 7 | **Validate student-segmentation profiles and stability** | Modelling | P2 | 3 | Future | Backlog | Профили кластеров интерпретированы, устойчивы к обработке пропусков и подтверждены экспертно. |
| 8 | **Design and evaluate a low-risk academic-support pilot** | Intervention | P1 | 5 | Future | Backlog | Есть сценарий действия, критерий эффекта, ответственный и этический протокол. |

## Настройка представлений

| Представление | Фильтр / группировка | Пользовательский смысл |
| --- | --- | --- |
| `Current iteration` | `iteration:@current`; группировка по `Status`; скрыть `Done` | Еженедельное управление ограниченным WIP |
| `Next iteration` | `iteration:@next`; сортировка `Priority`, затем `Estimate` | Подготовка задач без досрочного запуска |
| `Prioritized backlog` | `Status:Backlog`; сортировка `Priority`, `Area`, `Estimate` | Прозрачная очередь исследований |
| `Roadmap` | Группировка по `Iteration`; поля `Area`, `Deliverable`, `Data period` | Связь задач с исследовательскими результатами |
| `In review` | `Status:"In review"`; поля `Evidence / link`, `Deliverable` | Контроль качества документов, ноутбуков и PR |
| `My items` | `assignee:@me`; группировка по `Status` | Индивидуальная рабочая очередь |

## Связь с репозиторием

Первая карточка должна ссылаться на PR из ветки `chore/research-repository-restructure-20260821`. В этой ветке уже созданы обзор литературы, каталог данных, методология, реестр источников, сценарии проверки структуры и упорядоченная структура каталогов. Следующие карточки должны ссылаться на новые отдельные ветки и pull request, а не на прямые коммиты в `main`.

## Definition of Done

Карточка переводится в `Done`, только если результат воспроизводим, ссылка на артефакт добавлена в поле `Evidence / link`, ограничения и данные периода задокументированы, а для предиктивной аналитики описано допустимое педагогическое действие. Карточка не может быть завершена только на основании высокой метрики модели без проверки временного переноса и интерпретации ошибок.
