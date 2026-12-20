# Architecture

The JSON catalogue is the source of truth. The Python engine performs deterministic filtering and prompt composition. It does not call an AI model. The planned static web interface will consume the same catalogue. Keep user context local and avoid entering confidential data.
