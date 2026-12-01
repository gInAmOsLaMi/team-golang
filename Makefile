.PHONY: install check check-ui protocol-check

install:
	./install-team-golang.sh

check:
	./tools/ensure-ui-sources.sh
	./tools/check-environment.sh

check-ui:
	./tools/check-ui-dependencies.sh

protocol-check:
	@printf '%s\n' \
	  '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' \
	  '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}' \
	  | python3 tools/go_dev_mcp.py
