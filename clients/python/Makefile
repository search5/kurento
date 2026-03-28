KMC = java -jar $(shell dirname $(realpath $(lastword $(MAKEFILE_LIST))))/../../server/module-creator/target/kurento-module-creator-jar-with-dependencies.jar
CORE = $(shell dirname $(realpath $(lastword $(MAKEFILE_LIST))))/../../server/module-core/src/server/interface
ELEM = $(shell dirname $(realpath $(lastword $(MAKEFILE_LIST))))/../../server/module-elements/src/server/interface
FILT = $(shell dirname $(realpath $(lastword $(MAKEFILE_LIST))))/../../server/module-filters/src/server/interface
TPL = -t templates
OUT = -c generated

.PHONY: generate merge build clean doc

# Step 1: Generate code from KMD
generate:
	@rm -rf generated
	@mkdir -p generated
	$(KMC) -r $(CORE) $(TPL) $(OUT)
	$(KMC) -r $(ELEM) -dr $(CORE)/core.kmd.json $(TPL) $(OUT)
	$(KMC) -r $(FILT) -dr $(CORE)/core.kmd.json -dr $(ELEM)/elements.kmd.json $(TPL) $(OUT)

# Step 2: Merge manual source into generated (like Maven merging src + target)
merge: generate
	@# Append manual __init__.py exports to generated __init__.py
	@cat kurento_client/__init__.py >> generated/kurento_client/__init__.py
	@# Copy remaining manual source (skip __init__.py, already merged)
	@for f in kurento_client/*.py; do \
		name=$$(basename $$f); \
		[ "$$name" = "__init__.py" ] && continue; \
		cp $$f generated/kurento_client/$$name; \
	done
	@cp -r ../jsonrpc-python generated/kurento_jsonrpc 2>/dev/null || true
	@echo "Merged manual source into generated/"

# Step 3: Full build
build: merge

clean:
	rm -rf generated dist
