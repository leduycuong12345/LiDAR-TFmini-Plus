- 1) Đóng gói kèm models đã training trên colab bằng commandline trên win ở thư mục folder chính có file app.py và folder "/models/..." :
	pyinstaller --clean --onefile `
		--collect-all torch `
  		--collect-all torchvision `
  		--collect-all ultralytics `
		--collect-all inference_sdk `
 		--collect-all scipy `
  		--collect-all requests `
  		--hidden-import=scipy.special._cdflib `
  		--add-data "models/chars.pt;models" `
  		--add-data "models/plate.pt;models" `
  		app.py

or
	pyinstaller BienSo.spec --noconfirm
- 2) Chạy file python bằng cmd:
  	python app.py --detector roboflow --source 1