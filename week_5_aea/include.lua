-- include.lua
function Para(el)
  -- turn the whole paragraph into plain text
  local text = pandoc.utils.stringify(el)

  -- match: !include path
  local path = text:match("^!include%s+(.+)$")
  if not path then return nil end

  local fh = io.open(path, "r")
  if not fh then
    -- leave the original paragraph in place if the file can't be read
    return el
  end

  local contents = fh:read("*a")
  fh:close()

  -- parse included file as markdown and splice its blocks in
  return pandoc.read(contents, "markdown").blocks
end

