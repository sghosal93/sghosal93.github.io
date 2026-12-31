# Sam Ghosal

Personal website of Sambuddha (Sam) Ghosal. It is plain HTML with no build step.

## Put it online with GitHub Pages

1. On GitHub, signed in as `sghosal93`, create a public repository named `sghosal93.github.io`.
2. Choose **Add file > Upload files** and upload everything in this folder.
3. Open **Settings > Pages**. Set the source to **Deploy from a branch**, then `main` and `/ (root)`.

The site will be at https://sghosal93.github.io.

## Connect samghosal.com later

1. Buy the domain from any registrar.
2. In its DNS settings, add four `A` records for `@`: 185.199.108.153, 185.199.109.153, 185.199.110.153 and 185.199.111.153.
3. Add a `CNAME` record for `www` that points to `sghosal93.github.io`.
4. In **Settings > Pages**, enter `samghosal.com` as the custom domain. Turn on **Enforce HTTPS** once GitHub allows it.
5. In `index.html`, replace `https://sghosal93.github.io` with `https://samghosal.com`.

GitHub's current instructions: https://docs.github.com/pages

## Update the content

- Projects are in the list named `P` in `index.html`. Publications are in the list named `B`. Copy a line and change it.
- Everything else is ordinary text in `index.html`.
- To update the resume, replace `Sambuddha_Ghosal_Resume.pdf` and keep the same file name.
- `og.png` is the picture shown when the link is shared.

## Contact form

The form sends messages to sambuddha.ghosal@gmail.com through https://web3forms.com. The access key in `index.html` is public by design. To change the destination address, create a new key there and replace the old one.

## Citation counts

All counts on the site come from `citations.json`. Update the numbers and the `checked` date there, and every page follows. `pnas` is the 2018 PNAS paper and `sorghum` is the 2019 Plant Phenomics paper. Google Scholar refuses automatic requests from GitHub, so this is done by hand.

## Official logos

The site uses its own icons until each organization approves its logo. When you have approval, put the file in a `logos` folder and add a line to `LOGOS` in `index.html`, for example `bayer:'logos/bayer.svg'`. It then replaces the icon everywhere that organization appears.

`logos/github.svg` and `logos/orcid.svg` come from GitHub's and ORCID's own published files. Both owners allow them as links to your own profile. Do not recolor or reshape them.

`logos/iowastate.png` is the Iowa State University wordmark. The university approved it in December 2026 for the Iowa State section of the Projects page. Ask again before using it anywhere else. Keep it at least 0.17 inches tall in its own color, with clear space of twice that height on every side.

## Map data

The "Global cropland" picture on the home page uses real data, stored in `index.html` as `CROP` and `COAST`:

- Cropland: MODIS Combined Annual Land Cover (IGBP), 2024, from NASA GIBS, https://earthdata.nasa.gov. Reduced to a 1 degree grid.
- Yield: national cereal yields, 2024. Food and Agriculture Organization of the United Nations (2025), processed by Our World in Data, https://ourworldindata.org/grapher/cereal-yield (CC BY 4.0).
- Coastlines: Natural Earth, public domain.

Yields are national averages, so differences within a country do not show.
