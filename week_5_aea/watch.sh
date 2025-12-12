
#!/usr/bin/env sh
firefox public/index.html
find input.md figs -type f | entr ./compile.sh



