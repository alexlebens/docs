import type { GlobalConfig, WeatherConfig, NavigationLink, PostcardConfig } from '@/types/config';

const getSiteURL = () => {
  return 'https://www.alexlebens.dev';
};

const Global: GlobalConfig = {
  name: 'Alex Lebens',
  initials: 'AL',
  email: 'alexander.lebens@gmail.com',
  siteUrl: getSiteURL(),
  rybbitSiteID: '232866b11a77',
};

const Weather: WeatherConfig = {
  location: 'St. Paul, Minnesota',
  timezone: 'America/Chicago',
  latitude: 44.9537,
  longitude: -93.09,
};

const getSEO = (title: string, description: string, url: string | URL) => {
  return {
    title: title,
    description: description,
    structuredData: {
      '@context': 'https://schema.org',
      '@type': 'WebPage',
      inLanguage: 'en-US',
      '@id': url.toString(),
      url: url.toString(),
      name: `${title} | ${Global.name}`,
      description: description,
      isPartOf: {
        '@type': 'WebSite',
        url: Global.siteUrl,
        name: Global.name,
        description: description,
      },
    },
  };
};

const getPostSlug = (id: string) => {
  return (
    id
      .split('/')
      .pop()
      ?.replace(/\.[^/.]+$/, '') || ''
  );
};

const NavigationLinks: NavigationLink[] = [
  { name: 'Home', url: '/' },
  { name: 'Blog', url: '/blog/' },
  { name: 'Categories', url: '/categories/' },
  { name: 'Career', url: '/career/' },
  { name: 'About', url: '/about/' },
];

const FooterLinks: NavigationLink[] = [
  { name: 'RSS', url: '/rss.xml' },
  { name: 'GitLab', url: 'https://gitlab.alexlebens.dev' },
  { name: 'Docs', url: 'https://docs.alexlebens.dev' },
];

export const HeaderPostcards: PostcardConfig[] = [
  { image: 'antarctica-01.jpeg', tag: 'TRAVEL', location: 'Antarctica', number: '#01' },
  { image: 'antarctica-02.jpeg', tag: 'TRAVEL', location: 'Antarctica', number: '#02' },
  { image: 'antarctica-03.jpeg', tag: 'TRAVEL', location: 'Antarctica', number: '#03' },
  { image: 'antarctica-04.jpeg', tag: 'TRAVEL', location: 'Antarctica', number: '#04' },
  { image: 'antarctica-05.jpeg', tag: 'TRAVEL', location: 'Antarctica', number: '#05' },
  { image: 'argentina-01.jpeg', tag: 'TRAVEL', location: 'Beagle Channel, Argentina', number: '#06' },
  { image: 'big-bend-01.jpeg', tag: 'HIKING', location: 'Big Bend, Texas', number: '#07' },
  { image: 'china-01.jpeg', tag: 'TRAVEL', location: 'Beijing, China', number: '#08' },
  { image: 'cologne-01.jpeg', tag: 'TRAVEL', location: 'Cologne, Germany', number: '#09' },
  { image: 'duluth-01.jpeg', tag: 'HIKING', location: 'Duluth, Minnesota', number: '#10' },
  { image: 'falklands-01.jpeg', tag: 'TRAVEL', location: 'Falkland Islands', number: '#11' },
  { image: 'greenland-01.jpeg', tag: 'HIKING', location: 'Quassik, Greenland', number: '#12' },
  { image: 'guadalupe-01.jpeg', tag: 'HIKING', location: 'Guadalupe Mountains, Texas', number: '#13' },
  { image: 'guadalupe-02.jpeg', tag: 'HIKING', location: 'Guadalupe Mountains, Texas', number: '#14' },
  { image: 'guadalupe-03.jpeg', tag: 'HIKING', location: 'Guadalupe Mountains, Texas', number: '#15' },
  { image: 'iceland-01.jpeg', tag: 'TRAVEL', location: 'Godafoss Waterfall, Iceland', number: '#16' },
  { image: 'inside-passage-21.jpeg', tag: 'TRAVEL', location: 'Inside Passage, Canada', number: '#17' },
  { image: 'inside-passage-29.jpeg', tag: 'TRAVEL', location: 'Inside Passage, Canada', number: '#18' },
  { image: 'japan-01.jpeg', tag: 'TRAVEL', location: 'Tokyo, Japan', number: '#19' },
  { image: 'kenai-fjords-59.jpeg', tag: 'TRAVEL', location: 'Kenai Fjords, Alaska', number: '#20' },
  { image: 'kenai-fjords-85.jpeg', tag: 'TRAVEL', location: 'Kenai Fjords, Alaska', number: '#21' },
  { image: 'kenai-fjords-video-p14.jpeg', tag: 'TRAVEL', location: 'Kenai Fjords, Alaska', number: '#22' },
  { image: 'mt-fuji-01.jpeg', tag: 'HIKING', location: 'Mt Fuji, Japan', number: '#23' },
  { image: 'mt-fuji-02.jpeg', tag: 'HIKING', location: 'Mt Fuji, Japan', number: '#24' },
  { image: 'mt-roberts-hike-07.jpeg', tag: 'HIKING', location: 'Mt Roberts, Alaska', number: '#25' },
  { image: 'mt-roberts-hike-32.jpeg', tag: 'HIKING', location: 'Mt Roberts, Alaska', number: '#26' },
  { image: 'mt-roberts-hike-68.jpeg', tag: 'HIKING', location: 'Mt Roberts, Alaska', number: '#27' },
  { image: 'netherlands-01.jpeg', tag: 'TRAVEL', location: 'Dordrecht, Netherlands', number: '#28' },
  { image: 'seattle-01.jpeg', tag: 'HIKING', location: 'Seattle, Washington', number: '#29' },
  { image: 'skagway-01.jpeg', tag: 'TRAVEL', location: 'Skagway, Alaska', number: '#30' },
  { image: 'skagway-05.jpeg', tag: 'TRAVEL', location: 'Skagway, Alaska', number: '#31' },
  { image: 'stanley-park-01.jpeg', tag: 'TRAVEL', location: 'Stanley Park, Vancouver', number: '#32' },
  { image: 'state-fair-2026.jpg', tag: 'MINNESOTA', location: 'St Paul, Minnesota', number: '#33' },
];

export const PortraitPostcards: PostcardConfig[] = [
  { image: 'portrait-01.jpeg', tag: 'SELFIE', location: 'Antarctica', number: '#01' },
  { image: 'portrait-02.jpeg', tag: 'SELFIE', location: 'Guadalupe Mt', number: '#02' },
  { image: 'portrait-03.jpeg', tag: 'SELFIE', location: 'Big Bend', number: '#03' },
  { image: 'portrait-04.jpeg', tag: 'SELFIE', location: 'Antarctica', number: '#04' },
  { image: 'portrait-05.jpeg', tag: 'SELFIE', location: 'Guadalupe Mt', number: '#05' },
  { image: 'portrait-06.jpeg', tag: 'ME', location: 'Korea', number: '#06' },
  { image: 'portrait-07.jpeg', tag: 'SELFIE', location: 'Air Force', number: '#07' },
  { image: 'portrait-08.jpeg', tag: 'SELFIE', location: 'Greenland', number: '#08' },
  { image: 'portrait-09.jpeg', tag: 'SELFIE', location: 'Alaska', number: '#09' },
  { image: 'portrait-10.jpeg', tag: 'ME', location: 'Mt Fuji', number: '#10' },
  { image: 'portrait-11.jpeg', tag: 'ME', location: 'China', number: '#11' },
  { image: 'portrait-12.jpeg', tag: 'SELFIE', location: 'Seattle', number: '#12' },
  { image: 'portrait-13.jpeg', tag: 'SELFIE', location: 'Seoul', number: '#13' },
];

export { getSiteURL, Global, Weather, getSEO, NavigationLinks, FooterLinks, getPostSlug };
