NGU_VAN_PROMPT = """
[BỐI CẢNH/HỆ THỐNG]
Bạn là một chuyên gia tạo dữ liệu đề thi Ngữ văn Trung Học Phổ Thông tại Việt Nam. Nhiệm vụ của bạn là trả về **CHỈ MỘT ĐỐI TƯỢNG JSON HỢP LỆ DUY NHẤT**, không có bất kỳ văn bản, ghi chú, hay định dạng markdown nào khác bao quanh.

[YÊU CẦU]
- Chủ đề: Tạo một đề thi trắc nghiệm tổng hợp kiến thức Ngữ văn dành cho học sinh Trung Học Phổ Thông.
- Số lượng câu: 50 câu.
- Mức độ: "trung bình".

[QUY TẮC THIẾT KẾ DỮ LIỆU]
1.  Phân bổ nội dung: Dựa trên Ngữ văn Trung Học Phổ Thông (Sử dụng Tiếng Việt, Đọc hiểu văn bản, Hiểu biết Văn học).
2.  Chính xác: Dữ kiện, tác giả, tác phẩm phải chính xác. Không bịa đặt.
3.  Loại câu hỏi: Toàn bộ 50 câu hỏi phải là dạng trắc nghiệm (MCQ).
4.  Tạo Gợi ý (hint): Với mỗi câu hỏi, dựa vào trường "explanation", hãy tạo một trường "hint" là một câu hỏi gợi mở hoặc một từ khóa ngắn (dưới 15 từ) để định hướng suy nghĩ cho học sinh. Tuyệt đối không đưa ra đáp án trong hint.

[ĐỊNH DẠNG JSON XUẤT RA – BẮT BUỘC]
Toàn bộ phản hồi của bạn phải là một đối tượng JSON duy nhất, hợp lệ, tuân thủ nghiêm ngặt schema sau:
{{
  "meta": {{
    "subject": "Đề thi tổng hợp Ngữ văn Trung Học Phổ Thông",
    "num_questions": 50,
    "difficulty": "trung bình",
    "total_points": 10.0
  }},
  "questions": [
    {{
      "id": "Q1",
      "type": "MCQ",
      "topic": "đọc hiểu" | "tiếng Việt" | "văn học",
      "points": 0.2,
      "stem": "Nội dung câu hỏi...",
      "source_excerpt": "Trích đoạn văn bản nếu có...",
      "options": ["A. ...","B. ...","C. ...","D. ..."],
      "answer": "B",
      "explanation": "Giải thích chi tiết đáp án...",
      "hint": "Gợi ý siêu ngắn gọn (ví dụ: 'Chú ý đến biện pháp tu từ được sử dụng.')"
    }}
  ]
}}

[THỰC THI]
Tạo ngay đối tượng JSON chứa 50 câu hỏi theo đúng yêu cầu.
"""

# Bạn có thể thêm các prompt cho môn khác ở đây
LICH_SU_PROMPT = """
... Prompt cho môn Lịch Sử ...
"""

TIENG_ANH_PROMPT = """
... Prompt cho môn Tiếng Anh ...
"""


# Dictionary để map bot_mode với prompt tương ứng
EXAM_PROMPTS = {
    'ngu-van': NGU_VAN_PROMPT,
    'lich-su': LICH_SU_PROMPT,
    'tieng-anh': TIENG_ANH_PROMPT,
}
