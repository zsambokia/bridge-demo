# Factory runtime smoke

No external deployment descriptor or hosted runtime is defined by the approved project context. The approved scope permits a local runtime; therefore the deployed target for this Factory Development run is the clean, migrated workspace launched on `127.0.0.1:8766`.

The runtime smoke used an explicit absolute path to this workspace's virtual-environment Python and `manage.py`, created a local superuser, loaded `/admin/login/`, performed a CSRF-protected credential login, confirmed the authenticated admin index, and loaded both `/admin/stories/character/` and `/admin/stories/story/`. All endpoints returned success after authentication.

No credentials are stored in repository evidence.
