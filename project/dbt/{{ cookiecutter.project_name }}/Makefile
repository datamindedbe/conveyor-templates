current_dir:=$(shell pwd)
env_file:=$(current_dir)/.env
dbt_image_version:=v1.12.6
os_docker_flag:=
ifeq ($(shell uname -s),Linux)
	os_docker_flag += --add-host host.docker.internal:host-gateway
endif
docker_dbt_shell_command:=docker run --rm $(os_docker_flag) --env-file $(env_file) --entrypoint /bin/bash --privileged -it -e NO_DOCKER=1 --network=host -v $(current_dir):/workspace -w /workspace public.ecr.aws/dataminded/dbt:$(dbt_image_version)
docker_dbt_command:=docker run --rm $(os_docker_flag) --env-file $(env_file) -it -v $(current_dir):/workspace -w /workspace public.ecr.aws/dataminded/dbt:$(dbt_image_version)

supported_args=target models select
args = $(foreach a,$(supported_args),$(if $(value $a),--$a "$($a)"))

env:
	touch $(current_dir)/.env

shell: env
	eval "$(docker_dbt_shell_command)"

deps:
	dbt deps $(call args,$@)

manifest: env
	eval "$(docker_dbt_command)" ls $(call args,$@)
	cp $(current_dir)/target/manifest.json $(current_dir)/dags/manifest.json

debug:
	dbt debug $(call args,$@)

test:
	dbt test $(call args,$@)

run:
	dbt run $(call args,$@)

docs:
	dbt docs serve $(call args,$@)
