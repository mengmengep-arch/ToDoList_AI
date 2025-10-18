def add_task() -> None:
    """เพิ่มงานใหม่ (empty implementation)."""
    pass


def list_tasks() -> None:
    """ดูงานทั้งหมด (empty implementation)."""
    pass


def edit_task() -> None:
    """แก้ไขงาน (empty implementation)."""
    pass


def delete_task() -> None:
    """ลบงาน (empty implementation)."""
    pass


def main() -> None:
    """CLI เมนูหลักสำหรับผู้ใช้เลือกทำงาน (Thai).

    เมนูมีตัวเลือก:
    1. เพิ่มงานใหม่
    2. ดูงานทั้งหมด
    3. แก้ไขงาน
    4. ลบงาน
    5. ออกจากโปรแกรม
    """

    while True:
        print("\n=== เมนู ToDoList ===")
        print("1. เพิ่มงานใหม่")
        print("2. ดูงานทั้งหมด")
        print("3. แก้ไขงาน")
        print("4. ลบงาน")
        print("5. ออกจากโปรแกรม")

        choice = input("เลือกหมายเลข (1-5): ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            list_tasks()
        elif choice == "3":
            edit_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("ออกจากโปรแกรม")
            break
        else:
            print("เลือกไม่ถูกต้อง กรุณาเลือกหมายเลข 1-5")


if __name__ == "__main__":
    main()

