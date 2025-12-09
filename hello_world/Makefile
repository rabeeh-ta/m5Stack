# Dynamically detect the device port
DEVICE := $(shell ls /dev/cu.usbmodem* 2>/dev/null | head -n 1)

# Check if device was found
ifeq ($(DEVICE),)
$(error No M5Stack device found. Please connect your device and try again.)
endif

.PHONY: check-device
check-device:
	@echo "Detected device: $(DEVICE)"
	@if [ -z "$(DEVICE)" ]; then \
		echo "Error: No device found. Please connect your M5Stack device."; \
		exit 1; \
	fi

.PHONY: upload
upload: check-device
	@echo "Uploading files to device..."
	mpremote connect $(DEVICE) fs cp main.py :main.py
	mpremote connect $(DEVICE) fs cp utils.py :utils.py
	@echo "Running program..."
	mpremote connect $(DEVICE) exec "import main; main.run()"

.PHONY: copy
copy: check-device
	@echo "Uploading files to device..."
	mpremote connect $(DEVICE) fs cp main.py :main.py
	mpremote connect $(DEVICE) fs cp utils.py :utils.py

.PHONY: run
run: check-device
	@echo "Running program..."
	mpremote connect $(DEVICE) exec "import main; main.run()"

.PHONY: repl
repl: check-device
	mpremote connect $(DEVICE) repl

.PHONY: ls
ls: check-device
	mpremote connect $(DEVICE) fs ls

.PHONY: reset
reset: check-device
	mpremote connect $(DEVICE) reset

.PHONY: crypto-deploy
crypto-deploy: check-device
	@echo "Deploying crypto_api project..."
	mpremote connect $(DEVICE) fs cp crypto_api/main.py :main.py
	mpremote connect $(DEVICE) fs cp crypto_api/utils.py :utils.py
	@echo "Running crypto_api program..."
	mpremote connect $(DEVICE) exec "import main; main.run()"

.PHONY: crypto-copy
crypto-copy: check-device
	@echo "Copying crypto_api files to device..."
	mpremote connect $(DEVICE) fs cp crypto_api/main.py :main.py
	mpremote connect $(DEVICE) fs cp crypto_api/utils.py :utils.py
