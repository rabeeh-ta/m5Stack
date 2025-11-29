DEVICE = /dev/cu.usbmodem101

.PHONY: deploy
deploy:
	@echo "Deploying crypto_api project..."
	mpremote connect $(DEVICE) fs cp main.py :main.py
	mpremote connect $(DEVICE) fs cp utils.py :utils.py
	@echo "Running program..."
	mpremote connect $(DEVICE) exec "import main; main.run()"

.PHONY: upload
upload:
	@echo "Uploading files to device..."
	mpremote connect $(DEVICE) fs cp main.py :main.py
	mpremote connect $(DEVICE) fs cp utils.py :utils.py
	@echo "Running program..."
	mpremote connect $(DEVICE) exec "import main; main.run()"

.PHONY: copy
copy:
	@echo "Copying files to device..."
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
