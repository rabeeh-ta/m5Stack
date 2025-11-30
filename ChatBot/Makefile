DEVICE = /dev/cu.usbmodem101

.PHONY: deploy
deploy:
	@echo "Deploying ChatBot project..."
	mpremote connect $(DEVICE) fs cp main.py :main.py
	mpremote connect $(DEVICE) fs cp utils.py :utils.py
	mpremote connect $(DEVICE) fs cp config.py :config.py
	mpremote connect $(DEVICE) fs cp recorder.py :recorder.py
	mpremote connect $(DEVICE) fs cp display_utils.py :display_utils.py
	mpremote connect $(DEVICE) fs cp audio_handler.py :audio_handler.py
	mpremote connect $(DEVICE) fs cp hardware_init.py :hardware_init.py
	mpremote connect $(DEVICE) fs cp speaker.py :speaker.py
	@echo "Running program..."
	mpremote connect $(DEVICE) exec "import main; main.run()"

.PHONY: upload
upload:
	@echo "Uploading files to device..."
	mpremote connect $(DEVICE) fs cp main.py :main.py
	mpremote connect $(DEVICE) fs cp utils.py :utils.py
	mpremote connect $(DEVICE) fs cp config.py :config.py
	mpremote connect $(DEVICE) fs cp recorder.py :recorder.py
	mpremote connect $(DEVICE) fs cp display_utils.py :display_utils.py
	mpremote connect $(DEVICE) fs cp audio_handler.py :audio_handler.py
	mpremote connect $(DEVICE) fs cp hardware_init.py :hardware_init.py
	mpremote connect $(DEVICE) fs cp speaker.py :speaker.py
	@echo "Running program..."
	mpremote connect $(DEVICE) exec "import main; main.run()"

.PHONY: copy
copy:
	@echo "Copying files to device..."
	mpremote connect $(DEVICE) fs cp main.py :main.py
	mpremote connect $(DEVICE) fs cp utils.py :utils.py
	mpremote connect $(DEVICE) fs cp config.py :config.py
	mpremote connect $(DEVICE) fs cp recorder.py :recorder.py
	mpremote connect $(DEVICE) fs cp display_utils.py :display_utils.py
	mpremote connect $(DEVICE) fs cp audio_handler.py :audio_handler.py
	mpremote connect $(DEVICE) fs cp hardware_init.py :hardware_init.py
	mpremote connect $(DEVICE) fs cp speaker.py :speaker.py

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

