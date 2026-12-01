-- Gang Retaliation History 1.3.0 - migration helper only.
--
-- Gang Retaliation 1.5.6+ has History built in. This mod no longer records, tracks or shows anything; its only
-- job is to hand the log it recorded in earlier versions (data/history.log, plus the rotated history.log.old)
-- to Gang Retaliation, which calls GetMod("GangRetaliationHistory").getHistoryLines() once and imports it.
-- After one launch with both mods installed, this mod can be uninstalled.
--
-- CET's sandbox doesn't let one mod read another mod's files, so the export has to come from this mod itself:
-- GetMod(name) returns whatever this file returns.

local VERSION = "1.3.0"
local LOG_PATH = "data/history.log"

-- Oldest first: the rotated-aside file, then the live log.
local function getHistoryLines()
    local lines = {}
    for _, path in ipairs({ LOG_PATH .. ".old", LOG_PATH }) do
        local file = io.open(path, "r")
        if file then
            for line in file:lines() do
                lines[#lines + 1] = line
            end
            file:close()
        end
    end
    return lines
end

registerForEvent("onInit", function()
    local count = #getHistoryLines()
    print(string.format("[GangRetaliationHistory %s] migration helper: %d history line(s) available to Gang Retaliation", VERSION, count))
end)

return { getHistoryLines = getHistoryLines, version = VERSION }
