# Send a TestFlight build

This is the whole process for sending a build, and the shipping step for an Apple build inside a release. A build counts as sent only when App Store Connect shows it, and only the number the user asked to change was changed. Open [the example](../examples/testflight.md) before reporting.

Refuse a dirty tree, because the archive must match a commit. Inside a release, archive the revision it verified, run steps 1 and 2 as part of its step 8, and resume at step 3 to ship, with any bump in the repository's own path turned off.

To find out why an upload never arrived, only look and report. Check App Store Connect as in step 4, and if it does not list the build, read the archive path and its log back to the last step that shows evidence. Name the step that lost it, and never upload, distribute, or submit a build from a question.

1. **Find the repository's own archive path first**: a `fastlane` lane, a `Makefile` target, or a script. The scheme defaults to the one it uses. Read it end to end to learn whether it already bumps a number, uploads, or waits. When it archives but never uploads, add the export from step 3 and report the gap.

2. **Set the build number above both** the local one and the latest one App Store Connect has for that version. Change the marketing version only on `--version` or when the release sets it.
   - Local: `agvtool what-version` and `agvtool what-marketing-version`, or `MARKETING_VERSION` and `CURRENT_PROJECT_VERSION` in `project.pbxproj` or the xcconfig that sets them.
   - App Store Connect: `fastlane`'s `latest_testflight_build_number`, or the API's `GET /v1/builds?filter[app]=<app id>&filter[preReleaseVersion.version]=<version>&sort=-version&limit=1` with the machine's existing key. `altool --list-apps` lists apps, not builds.
   - Commit the bump when the repository tracks these files.

3. **Archive and upload.** Run the repository's path, or without one:

   ```bash
   xcodebuild -scheme <scheme> -configuration Release -destination 'generic/platform=iOS' -archivePath "$SCRATCH/<scheme>.xcarchive" archive
   xcodebuild -exportArchive -archivePath "$SCRATCH/<scheme>.xcarchive" -exportOptionsPlist <plist> -exportPath "$SCRATCH/export"
   ```

   In the plist, set `method` to `app-store-connect` and `destination` to `upload`, so that the export uploads. Report a signing error with the identity it wanted, and never change signing settings, the team, or the bundle identifier to make an archive pass.

4. **Confirm that App Store Connect lists the build** (`fastlane pilot builds`, or the API call from step 2). Poll its processing state for up to about 30 minutes, with a status line per check, until it is valid or failed.
   - A build that never appears after the upload reported success is a failed upload. Say which step lost it.
   - A build still processing after 30 minutes is reported as uploaded and still processing, with the command that rechecks it. Leave step 5 pending.

5. **Add the processed build** to the internal group from `--group`, or to the one the repository's path names. Write its "what to test" notes from the commit subjects since the previous uploaded build. Submit it for external beta review only on `--submit`.

6. **Report** the version, build number, commit, processing state, and group, and any manual step that the repository's path should take over.
