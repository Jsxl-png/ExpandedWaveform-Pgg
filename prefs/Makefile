TARGET := iphone:clang:16.5:15.0
ARCHS = arm64 arm64e
THEOS_PACKAGE_SCHEME ?= rootless

include $(THEOS)/makefiles/common.mk

BUNDLE_NAME = ExpandedWaveformPggPrefs
ExpandedWaveformPggPrefs_FILES = ICRootListController.m ICLibraryController.m ../Shared/ICShared.m
ExpandedWaveformPggPrefs_INSTALL_PATH = /Library/PreferenceBundles
ExpandedWaveformPggPrefs_FRAMEWORKS = UIKit Foundation PhotosUI UniformTypeIdentifiers AVFoundation CoreMedia CoreGraphics ImageIO QuartzCore
ExpandedWaveformPggPrefs_PRIVATE_FRAMEWORKS = Preferences
ExpandedWaveformPggPrefs_CFLAGS = -fobjc-arc -Wno-deprecated-declarations -Wno-nullability-completeness -I$(THEOS)/vendor/include
ExpandedWaveformPggPrefs_LDFLAGS = -F$(THEOS_SDK_PATH)/System/Library/PrivateFrameworks
ExpandedWaveformPggPrefs_INFO_PLIST = Resources/Info.plist

include $(THEOS_MAKE_PATH)/bundle.mk
