import { defineConfig } from 'astro/config';

export default defineConfig({
  vite: {
    server: {
      fs: {
        // Serve the shared artwork and original capture without exposing the repository.
        allow: [
          '.',
          '../docs/images',
          '../packages/jetbrains/META-INF/pluginIcon.svg',
          '../previews/vscode/northline/departure-board.png',
          '../previews/jetbrains/northline/timetable.png',
          '../previews/zed/northline/telemetry.png',
        ],
      },
    },
  },
});
