# Theme Generator

> [!WARNING]
> This is just a preview version. I'm thinking about rewriting it in Rust, considered its better
> aspects compared to Python. It might or might not be a thing, I will decide in the future.

## Instructions

- main python script that calls submodules
  - read `colors.json`
  - `for` loop on each theme in `colors.json` to pass its name as argument to submodules
- one submodule for each type of file
  - generate content by reading templates
  - write content to `~/.config/themes/\<theme_name\>/colorschemes/`

## Roadmap

- [x] main script
  - [x] load themes from `colors.json`
  - [x] `for` loop on each theme
  - [x] calls to submodules
- [ ] submodules
  - [ ] conf
    - [ ] generate content
    - [x] write to file
  - [ ] css
    - [ ] generate content
    - [ ] write to file
  - [ ] ini
    - [ ] generate content
    - [ ] write to file
  - [ ] json
    - [ ] generate content
    - [ ] write to file
  - [ ] lua
    - [ ] generate content
    - [ ] write to file
  - [ ] micro
    - [ ] generate content
    - [ ] write to file
  - [ ] rasi
    - [ ] generate content
    - [ ] write to file
  - [ ] toml
    - [ ] generate content
    - [ ] write to file
