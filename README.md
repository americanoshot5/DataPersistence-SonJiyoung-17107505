# DataPersistence PoC

반도체 시료 생산주문관리 시스템의 **데이터 영속성 처리** Proof of Concept (SQLite 기반).

## 목적

애플리케이션을 재시작해도 데이터가 유지되는 영속성 구조와, Sample/Order 테이블에 대한 CRUD가 정상 동작하는지 검증한다.

## 구조

```
poc-data-persistence/
├── db.py                          # SQLite 연결 및 스키마 초기화
├── models/
│   ├── sample.py                  # Sample 엔티티
│   └── order.py                   # Order 엔티티
├── repositories/
│   ├── sample_repository.py       # samples 테이블 CRUD
│   └── order_repository.py        # orders 테이블 CRUD
├── data/
│   └── sample_order.db            # SQLite DB 파일 (gitignore 대상)
└── main.py                        # 콘솔 데모 진입점
```

## 실행

```bash
python main.py
```

시료/주문을 등록한 뒤 프로그램을 종료하고 다시 실행해도 `data/sample_order.db`에 저장된 데이터가 그대로 조회됨을 확인할 수 있다.

## 검증 결과

1차 실행: 시료(S-001) 등록 → 주문(ORD-001) 등록 → 종료
2차 실행(새 프로세스): 시료 목록/주문 목록 조회 시 1차 실행에서 저장한 데이터가 그대로 유지됨을 확인.
