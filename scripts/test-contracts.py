from pathlib import Path
import plistlib
root=Path(__file__).resolve().parents[1]
s=(root/'src/Tweak.m').read_text()
checks={
 'expanded-only geometry':'b.size.width < 280' in s and 'b.size.height < 100' in s,
 'top attached card gate':'CGRectGetMinY(r) <= top + 24' in s,
 'right upper native attachment':'host.bounds.size.width * .80' in s and 'host.bounds.size.height * .46' in s,
 'unique attachment fail-closed':'if (result.count > 1) return @[]' in s,
 'no fake floating fallback':'static void ICHideFloating(void) {}' in s and 'ICShowFloating' not in s,
 'audio and lock gates':'ICPlaybackAllowed()' in s and 'ICLocked' in s,
 'native restoration':'ICRestoreSnapshots' in s and 'a.layer.hidden = YES' in s,
 'iOS 15 through 17.3.1 version guard':'version.majorVersion > 17' in s and 'version.minorVersion > 3' in s and 'version.patchVersion > 1' in s,
}
page=plistlib.loads((root/'prefs/Resources/Root.plist').read_bytes())
checks['Chinese plugin and author branding']='展开右侧音波替换' in str(page) and '作者 pgg' in str(page)
checks['original excerpt not copied']='GIFInsideHost' not in s and 'GIFDynamicInsideRight' not in s
for k,v in checks.items(): print(('PASS' if v else 'FAIL'),k)
assert all(checks.values()),'source contract failed'
