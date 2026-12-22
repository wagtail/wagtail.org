# Frontend tooling

## What's included

- [Sass](http://sass-lang.com/) CSS with [auto-prefixing](https://github.com/postcss/autoprefixer).
- [TypeScript](https://www.typescriptlang.org/) for ES2015+ JavaScript, and TypeScript support.
- [webpack-dev-server](https://v4.webpack.js.org/configuration/dev-server/) for autoreloading.
- [Webpack](https://webpack.js.org/) for module bundling.
    - With `ts-loader` to process JavaScript and TypeScript.
    - With `css-loader`, `postcss-loader`, and `sass-loader` to process stylesheets.
- CSS linting with `stylelint`
- JS linting with `eslint`
- JS testing with Jest. Run `npm test`, `npm run test:watch`, or `npm run test:coverage`.
- Accessibility testing with [pa11y-ci](https://github.com/pa11y/pa11y-ci). Install it with `npm install -g pa11y-ci`, start the site at `http://localhost:8000`, then run `npm run pa11y` to check the pages in the local sitemap.

## Developing with it

- To start the development environment, follow instruction in README.md in the project root
- Source files for developing your project are in `static` and the distribution folder for the compiled assets is `static_compiled`. Don't make direct changes to the `static_compiled` directory as they will be overwritten.
- The Django page-rendering tests use the frontend asset manifests. When running them outside Docker, run `npm run build:prod` and `python manage.py collectstatic --noinput` with the test settings before running `python manage.py test`.

## Django Pattern Library

The site uses [Django Pattern Library](https://torchbox.github.io/django-pattern-library/) which can be found at http://localhost:8000/pattern-library. We encourage keeping this populated and up to date. Along with a Components and Pages directory there is also a Style Guide directory which contains templates that are intended to be used to showcase available patterns and styles.

## Iconography

Browse the available icons in the [Pattern Library](http://localhost:8000/pattern-library/pattern/patterns/styleguide/icons.html).

- Optimise new SVGs with a tool such as [SVGO](https://github.com/svg/svgo) before adding to the [shared SVG sprite](../../wagtailio/project_styleguide/templates/patterns/includes/svg_sprites.html).
- Prefer using the [`icon.html` template](../../wagtailio/project_styleguide/templates/patterns/components/icon/icon.html) over directly writing SVG code.

```django
{% include "patterns/components/icon/icon.html" with icon="arrow" variant="simple" classes="arrow" only %}
```

## Images

Prefer SVGs over raster images wherever possible. SVGs are easier to theme for dark mode support and scale without quality loss. For example, favicons should use SVG format where browser support allows.

For any raster images that must be kept, optimise them manually using [Squoosh](https://squoosh.app/) or equivalent before committing.

## Grid

The site uses a grid system across 3 breakpoints:

- Large: 2 gutter columns, 5 main columns
- Medium: 2 gutter columns, 3 main columns
- Small: 2 gutter columns, 2 main columns

To use the system wrap a component in `<div class="grid">` and then align your component accordingly.
