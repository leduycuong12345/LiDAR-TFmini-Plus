- 1) Đóng gói kèm models đã training trên colab bằng commandline trên win ở thư mục folder chính có file app.py và folder "/models/..." :
	pyinstaller --onefile `
  		--add-data "models/chars.pt;models" `
  		--add-data "models/plate.pt;models" `
  		app.py