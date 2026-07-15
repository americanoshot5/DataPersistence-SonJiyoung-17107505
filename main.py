import sys
from datetime import datetime

from db import get_connection, init_db
from models.order import Order
from models.sample import Sample
from repositories.order_repository import OrderRepository
from repositories.sample_repository import SampleRepository


def show_menu() -> None:
    print("\n==================== DataPersistence PoC (SQLite) ====================")
    print("[1] 시료 등록   [2] 시료 목록   [3] 시료 재고 수정   [4] 시료 삭제")
    print("[5] 주문 등록   [6] 주문 목록")
    print("[0] 종료")


def register_sample(repo: SampleRepository) -> None:
    sample_id = input("시료 ID > ").strip()
    name = input("이름 > ").strip()
    avg_time = float(input("평균 생산시간(min/ea) > ").strip())
    yield_rate = float(input("수율(0~1) > ").strip())
    stock = int(input("초기 재고 > ").strip())
    try:
        repo.create(Sample(sample_id, name, avg_time, yield_rate, stock))
        print(f"시료 '{name}' 등록 완료 (DB 저장됨).")
    except Exception as e:
        print(f"등록 실패: {e}")


def list_samples(repo: SampleRepository) -> None:
    samples = repo.find_all()
    if not samples:
        print("등록된 시료가 없습니다.")
        return
    print(f"\n{'ID':<10}{'이름':<20}{'평균생산시간':<14}{'수율':<8}{'재고':<8}")
    for s in samples:
        print(f"{s.sample_id:<10}{s.name:<20}{s.avg_production_time:<14}"
              f"{s.yield_rate:<8}{s.stock_quantity:<8}")


def update_stock(repo: SampleRepository) -> None:
    sample_id = input("재고를 수정할 시료 ID > ").strip()
    if repo.find_by_id(sample_id) is None:
        print("존재하지 않는 시료 ID입니다.")
        return
    new_stock = int(input("새 재고 수량 > ").strip())
    repo.update_stock(sample_id, new_stock)
    print("재고 수정 완료.")


def delete_sample(repo: SampleRepository) -> None:
    sample_id = input("삭제할 시료 ID > ").strip()
    repo.delete(sample_id)
    print("삭제 완료.")


def register_order(sample_repo: SampleRepository, order_repo: OrderRepository) -> None:
    order_no = input("주문번호 > ").strip()
    sample_id = input("시료 ID > ").strip()
    if sample_repo.find_by_id(sample_id) is None:
        print("존재하지 않는 시료 ID입니다.")
        return
    customer_name = input("고객명 > ").strip()
    quantity = int(input("주문 수량 > ").strip())
    order = Order(
        order_no=order_no,
        sample_id=sample_id,
        customer_name=customer_name,
        quantity=quantity,
        status="RESERVED",
        created_at=datetime.now().isoformat(timespec="seconds"),
    )
    order_repo.create(order)
    print(f"주문 '{order_no}' 등록 완료 (DB 저장됨).")


def list_orders(repo: OrderRepository) -> None:
    orders = repo.find_all()
    if not orders:
        print("등록된 주문이 없습니다.")
        return
    print(f"\n{'주문번호':<20}{'시료ID':<10}{'고객명':<15}{'수량':<8}{'상태':<12}{'접수일시':<20}")
    for o in orders:
        print(f"{o.order_no:<20}{o.sample_id:<10}{o.customer_name:<15}"
              f"{o.quantity:<8}{o.status:<12}{o.created_at:<20}")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stdin.reconfigure(encoding="utf-8")
    init_db()
    conn = get_connection()
    sample_repo = SampleRepository(conn)
    order_repo = OrderRepository(conn)

    actions = {
        "1": lambda: register_sample(sample_repo),
        "2": lambda: list_samples(sample_repo),
        "3": lambda: update_stock(sample_repo),
        "4": lambda: delete_sample(sample_repo),
        "5": lambda: register_order(sample_repo, order_repo),
        "6": lambda: list_orders(order_repo),
    }

    try:
        while True:
            show_menu()
            choice = input("선택 > ").strip()
            if choice == "0":
                print("종료합니다.")
                return
            action = actions.get(choice)
            if action is None:
                print("올바른 메뉴를 선택하세요.")
                continue
            action()
    finally:
        conn.close()


if __name__ == "__main__":
    main()
