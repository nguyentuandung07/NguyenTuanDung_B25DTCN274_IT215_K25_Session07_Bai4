from fastapi import FastAPI, HTTPException
import logging

app = FastAPI()

# Cấu trúc dữ liệu đã được tối ưu hóa sang dạng Dict để tra cứu O(1)
orders_db = {
    1: {"code": "SP001", "payment_status": "PAID", "method": "BANK_TRANSFER"},
    2: {"code": "SP002", "payment_status": "UNPAID", "method": "NONE"},
}

# Cấu hình logging cơ bản để lưu lỗi vào file/console thay vì trả về cho User
logging.basicConfig(level=logging.ERROR)


@app.get("/orders/{order_id}/payment")
async def get_order_payment(order_id: int):
    try:
        # Bẫy 1: Cập nhật/Tra cứu đơn hàng không tồn tại
        if order_id not in orders_db:
            raise HTTPException(
                status_code=404, detail=f"Order with ID {order_id} not found."
            )

        # Mô phỏng một lỗi logic hệ thống ẩn (Bẫy 2)
        # Ví dụ: Giả sử order_id = 99 gây ra lỗi chia cho 0 bên trong logic tính toán
        if order_id == 99:
            faulty_calculation = 10 / 0

        # Tra cứu O(1)
        order_data = orders_db[order_id]

        return {
            "order_id": order_id,
            "payment_status": order_data["payment_status"],
            "method": order_data["method"],
        }

    except HTTPException:
        # Cho phép các ngoại lệ có chủ ý (như lỗi 404 ở trên) được pass qua
        raise
    except Exception as e:
        # Bẫy 2: Bắt toàn bộ lỗi thô (Crash Error) chưa được xử lý
        # Ghi log chi tiết lỗi cho Dev/Admin đọc
        logging.error(
            f"System crash on order_id {order_id}: {str(e)} - Stack trace hidden."
        )

        # Trả về thông báo thân thiện, tuyệt đối KHÔNG lộ tên file hay số dòng
        raise HTTPException(
            status_code=500,
            detail="An internal system error occurred while processing your request. Please try again later.",
        )
