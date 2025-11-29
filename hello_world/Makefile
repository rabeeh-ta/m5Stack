DEVICE = /dev/cu.usbmodem101

.PHONY: upload
upload:
	@echo "Uploading files to device..."
	mpremote connect $(DEVICE) fs cp main.py :main.py
	mpremote connect $(DEVICE) fs cp utils.py :utils.py
	@echo "Running program..."
	mpremote connect $(DEVICE) exec "import main; main.run()"

.PHONY: copy
copy:
	@echo "Uploading files to device..."
	mpremote connect $(DEVICE) fs cp main.py :main.py
	mpremote connect $(DEVICE) fs cp utils.py :utils.py

.PHONY: run
run:
	@echo "Running program..."
	mpremote connect $(DEVICE) exec "import main; main.run()"

.PHONY: repl
repl:
	mpremote connect $(DEVICE) repl

.PHONY: ls
ls:
	mpremote connect $(DEVICE) fs ls

.PHONY: reset
reset:
	mpremote connect $(DEVICE) reset

.PHONY: crypto-deploy
crypto-deploy:
	@echo "Deploying crypto_api project..."
	mpremote connect $(DEVICE) fs cp crypto_api/main.py :main.py
	mpremote connect $(DEVICE) fs cp crypto_api/utils.py :utils.py
	@echo "Running crypto_api program..."
	mpremote connect $(DEVICE) exec "import main; main.run()"

.PHONY: crypto-copy
crypto-copy:
	@echo "Copying crypto_api files to device..."
	mpremote connect $(DEVICE) fs cp crypto_api/main.py :main.py
	mpremote connect $(DEVICE) fs cp crypto_api/utils.py :utils.py
