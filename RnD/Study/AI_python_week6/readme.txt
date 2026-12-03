- 1) Đóng gói kèm models đã training trên colab bằng commandline trên win ở thư mục folder chính có file app.py và folder "/models/..." :
	cài thư viện:
		python -m pip install pyserial
		python -m pip install inference_sdk
		python -m pip install ultralytics
 rồi ok:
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
- 2) Chạy file python bằng cmd test bình thường:
  	python app.py --detector roboflow --source 1
- 3) chạy file python cmd test nhận data-fake từ stm32, CMD quyền admin:
	python fake_stm32.py COM20
	python app.py --serial COM21 --limit 20