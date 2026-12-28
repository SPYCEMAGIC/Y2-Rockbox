# Where changes belong

The parent repository tracks releases, compatibility, project checks, synthetic inputs and a pinned submodule. The player fork builds Android resources, Java integration and native Rockbox. Review player changes there first. Update the parent pin with the matching build evidence and [post-V2.5 notes](../POST_V25.md).

A player APK cannot control the first illuminated frame before Android. Separate panel initialisation, kernel handoff, animation and application reveal when analysing startup. For FM, distinguish antenna reception, receiver state, Android routing and audible programme. The [offline tests](../testing/README.md) exercise contracts only. Privileged receivers, manufacturer images, signing material and device records are outside the public build.
